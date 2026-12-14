================
Bika Aquaculture
================

Bika Aquaculture extends SENAITE and several Bika add-ons built on
SENAITE, including ``bika.coa`` and ``bika.extras``. It helps laboratories
manage aquatic animal samples. A case groups related samples so staff can record their
origin, track testing and issue a Certificate of Analysis (COA).

Features
--------

- Manage species, life stages and purposes of testing.
- Group samples by case (batch) and record animal locations.
- Generate multi-sample certificates with the Bika Aquaculture report template.

Examples
--------

For a shipment of shrimp samples, create a case and register the samples
against it. Record the species and life stage. Once results are verified,
select samples from the same case and animal location and preview the
certificate using the ``AquaCultureMulti.pt`` template.

Documentation
-------------

For a local installation, see `Running Bika Aquaculture with Docker`_.
For an existing SENAITE site, follow `Installation`_ below.

Translations
------------

Translation files and the message template are in
``src/bika/aquaculture/locales/``.

Installation
------------

For a compatible SENAITE installation, add ``bika.aquaculture`` to the
existing Buildout eggs. Check the dependency revisions in this repository's
``buildout.cfg`` before installing::

    [buildout]
    eggs +=
        bika.aquaculture

Run ``bin/buildout``, restart the instance and activate Bika Aquaculture
in the Plone Add-ons control panel.

Running Bika Aquaculture with Docker
------------------------------------

The Ingwe 4.3 candidate builds from this checkout using Docker Compose.
A full build and fresh installation still need verification.

Quick start
~~~~~~~~~~~

Install Docker with the Compose plugin. In the repository root, create
a local ``.env`` file beside ``compose.yaml``. Set ``PASSWORD`` to a unique
password for the initial ``admin`` account. Replace the example value
before starting Bika Aquaculture::

    PASSWORD=replace-with-your-own-password

Keep ``.env`` private. From the repository root, run::

    docker compose up --build

Once the site is ready, open http://localhost:8080/aqua and sign in as
``admin`` with the password you configured. The port is bound to localhost.

Changing the admin password
~~~~~~~~~~~~~~~~~~~~~~~~~~~

For an existing site, follow the Bika LIMS guide to
`changing the admin password
<https://www.bikalims.org/new-manual/some-technical-matters/changing-the-admin-password>`_.
Editing ``.env`` alone does not reset an existing account.

Rebuilding and stopping
~~~~~~~~~~~~~~~~~~~~~~~

Run ``docker compose up --build`` again after editing the add-on. Docker
uses the local Bika Aquaculture source and the revisions in ``release.cfg``
for both image builds and container startup. For development, the default
``buildout.cfg`` pins core repositories and follows the ``ingwe4.3``
and ``aqua`` branches.
The local image is named ``bika.aquaculture:4.3-candidate``.

Press Ctrl+C to stop the foreground process. In the same shell, remove
the containers with::

    docker compose down

The named volume ``aqua-data`` keeps site data between runs. Back it up
before upgrading. Running ``docker compose down -v`` deletes the volume.

Backup and recovery
~~~~~~~~~~~~~~~~~~~

See the Bika LIMS `Production Backup and Restore Procedure
<https://github.com/bikalims/bika.lims/blob/main/docs/production-backup-and-restore.md>`_.

The guide covers Buildout-managed installations. Adapt its commands to
your Docker storage layout.

For Bika Aquaculture, the Compose service is ``aqua`` and its ``aqua-data``
volume is mounted at ``/data``. Back up ``filestorage`` and ``blobstorage``
together and verify the restore in a separate volume before upgrading.

Upgrading
~~~~~~~~~

Test the target revision on the restored copy with outgoing email
disabled. Use a separate Compose project for the test and stop the
original service if both use port 8080. In the test project, rebuild
with ``docker compose up -d --build``. In Plone's Add-ons
control panel, review and apply the available upgrades. Check sample
storage, historical PDF and CSV downloads, and a new COA preview.

Only repeat the upgrade on the original site after the test succeeds
and you have a current backup. Stop the trial first to free port 8080.
If the upgrade fails, restore the pre-upgrade backup into a fresh volume
with the matching code revision.

Contribute
----------

- Source code: https://github.com/bikalims/bika.aquaculture
- Issue tracker: https://github.com/bikalims/bika.aquaculture/issues

Support
-------

When reporting a problem, include the Git revision, installation method
and steps to reproduce it. Remove passwords and laboratory or client
data from logs and screenshots.

License
-------

The project is licensed under the GPLv2.
