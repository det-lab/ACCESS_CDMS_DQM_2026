# Private DataCat instances: deployment plan

Goal: test registration, search, fetch and transfer with the CDMS `DataCat` client (`CDMSDataCatalog`)
against private servers, not production. The production server (`https://scdms.slac.stanford.edu/datacat-v0.6/`)
redirects both the web UI and the REST API to SLAC CAS login. The client reads `auth_type`, `auth_key_id`
and `auth_secret_key` from its config file; the shipped `cfg/default.cfg` has none.

## Server: github.com/slaclab/datacat

* BSD-style license. Maven monorepo, Java 8 target (JDK 11+ needs a JAXB shim). Jersey REST layer.
* Datastore is MySQL (`DAOFactoryMySQL` is hard-wired); schema in `test/src/main/resources/org/srs/datacat/test/mysql-schema.sql`.
* The `webapp` module depends on SLAC-internal libraries (`org-srs-web-base`, `org-srs-groupmanager-*`) and a
  hard-coded GroupManager URL. Not reusable.
* The `rest` module is generic: `App(DataSource, ModelProvider, DcUserLookupService)`. `DcUserLookupService`
  has two methods (look up a user; list a user's groups). The datasource comes from JNDI (`jdbc/datacat-prod` in the webapp).
* Deploy the `rest` layer only, with a small local user-lookup class and a thin `App` subclass like the webapp's.
  Servlet API 3.0.1: use Tomcat 9 (10+ moves to `jakarta`).

## Steps

1. Ask the DataCat maintainers: production server version (`datacat-v0.6` vs the repo's 5.4-SNAPSHOT),
   production schema, a metadata export of the 42 reference series, the folder and site conventions `CDMSDataCatalog` expects.
2. Build `core`, `vfs`, `datacat-impl`, `rest` with JDK 11 in a container. Third-party dependencies resolve from SLAC's Nexus; not yet checked.
3. Run with Docker Compose: `mysql:8.0` and Tomcat 9, schema loaded, `jdbc/datacat-prod` exposed through JNDI.
4. Auth: local user-lookup class plus Tomcat basic auth. Check whether the Python client's HMAC option or a
   no-auth setting works against it.
5. Point `CDMSDataCatalog` at it (config file `url`); smoke-test `dc-mkdir`, `dc-register`, `dc-search`, `dc-ls`, `dc-fetch`, `dc-rm`.
6. Seed with the reference-series metadata. Test SSH transfer (`dc-transfer-loop --ssh`) between two VMs, and `dc-fetch`
   from a private bucket in the Jetstream2 object store standing in for the OSN. Globus later: whether Jetstream2 offers an endpoint is not known.
7. Bake the working setup into the base image and launch script.

## Risks

* Schema drift from production.
* Server version mismatch with production.
* Auth integration with the client is unverified.
* The `rest` module may depend on webapp-supplied pieces; unknown until built.
* Maintenance effort (Java builds, auth glue) is staff time, not an allocation cost.

## Allocation effect

No compute change if the catalog runs on the existing test and developer VMs. About +0.2 TB storage.
Transfer tests with two `m3.small` VMs: about 30 SU per month.

## Constraints

Nothing is changed in the CDMS `DataCat` repo (SLAC policy forbids AI contributions to it). The server work happens in this repository's
deployment files and in the open-source server's own repo only as a consumer.
