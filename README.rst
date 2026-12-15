================
Bika Aquaculture
================

Bika Aquaculture extends SENAITE and Bika add-ons such as ``bika.coa``
and ``bika.extras`` for laboratories that handle aquatic animal samples.
Laboratory staff can group samples into cases, record where they came
from, track testing and issue a Certificate of Analysis (COA).

Table of contents
-----------------

- `Quick start`_ with Docker
- `Installation`_ on an existing SENAITE site
- `Features`_ and `Examples`_
- `Changing the admin password`_
- `Rebuilding and stopping`_
- `Backup and recovery`_
- `Upgrading`_
- `Component Versions`_
- `Translations`_
- `Contribute`_, `Support`_ and `License`_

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

**Ingwe 4.3 release candidate.** A full Docker build and fresh installation
still need verification.

Quick start
~~~~~~~~~~~

**1. Configure the administrator password**

Install Docker with the Compose plugin. In the repository root, create
a local ``.env`` file beside ``compose.yaml``. Set ``PASSWORD`` to a unique
password for the initial ``admin`` account. Replace the example value
before starting Bika Aquaculture::

    PASSWORD=replace-with-your-own-password

Keep ``.env`` private.

**2. Build and start Bika Aquaculture**

For a fresh deployment, run the following from the repository root.
If an older standalone container uses the same volume, stop it first.
Never run two database servers against the same files. The new site ID
does not rename an existing ``/aqua`` site.

Start the services::

    docker compose up --build

Compose waits for ``zeo`` to accept connections before starting
``instance1``. Only ``instance1`` creates the site and applies the default
profiles from ``buildout.cfg``. Once it serves ``/bikalims``, Compose
starts ``instance2``. Check progress in another terminal with
``docker compose ps`` and ``docker compose logs -f instance1``.

**3. Sign in**

Once the site is ready, open http://localhost:8080/bikalims and sign in as
``admin`` with the password you configured. The second client serves the same site
at http://localhost:8081/bikalims. Both ports are bound to localhost.

Changing the admin password
~~~~~~~~~~~~~~~~~~~~~~~~~~~

For an existing site, follow the Bika LIMS guide to
`changing the admin password in Bika LIMS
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

For Bika Aquaculture, the ``zeo`` service owns the ``aqua-data``
volume mounted at ``/data``. Back up ``filestorage`` and ``blobstorage``
together and verify the restore in a separate volume before upgrading.

Upgrading
~~~~~~~~~

Test the target revision on the restored copy with outgoing email
disabled. Use a separate Compose project for the test and stop the
original service if the projects share ports 8080 and 8081. In the test project, rebuild
with ``docker compose up -d --build``. In Plone's Add-ons
control panel, review and apply the available upgrades. Check sample
storage, historical PDF and CSV downloads, and a new COA preview.

For Bika Reports, verify that reports can be deactivated and that the
analysis catalog contains ``getSamplePointUID`` and ``getAnalysisSpecUID``.
Test filters against existing analyses to confirm they were reindexed.

Only repeat the upgrade on the original site after the test succeeds
and you have a current backup. Stop the trial first to free both ports.
If the upgrade fails, restore the pre-upgrade backup into a fresh volume
with the matching code revision.

Component Versions
------------------

Bika Aquaculture for Ingwe 4.3 includes the following SENAITE and Bika
packages. Package versions identify the Python distributions. Profile
versions come from each default Plone profile's ``metadata.xml`` and
determine which upgrades Plone offers. A dash means there is no default
profile. The GitHub links for dependencies pinned in ``release.cfg``
open the selected commits.

.. list-table::
   :header-rows: 1

   * - Component
     - Package version
     - Profile version
     - License
     - Upstream Source
   * - bika.aquaculture
     - 1.0.2
     - 1.0.2
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/bika.aquaculture/tree/v1.0.2>`__
   * - senaite.core
     - 2.7.0
     - 2777
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.core/tree/ad7f240ea35ba69a16e194f79af0ac4d898c582f>`__
   * - senaite.lims
     - 2.7.0
     - 2700
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.lims/tree/f6675a62693bd09c524a87ee8c2b748a4a8d7912>`__
   * - senaite.app.listing
     - 2.7.0
     - 2701
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.app.listing/tree/cbaa19f95fff265bfcd4754423247d5780508021>`__
   * - senaite.app.spotlight
     - 2.7.0
     - 2705
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.app.spotlight/tree/ab12cdc7ea2caf424ff3a65420f831d7893e3e8b>`__
   * - senaite.app.supermodel
     - 2.7.0
     - —
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.app.supermodel/tree/b3379322dd6b0e19ab9a1ca6b24bb306f39e9d72>`__
   * - senaite.impress
     - 2.7.0
     - 2705
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.impress/tree/06934f9141ed80198de6691dd33fe1535b0749ae>`__
   * - senaite.storage
     - 2.7.0
     - 2714
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.storage/tree/a5838e47e5f110a1f92b174749a31aa9fbbcf438>`__
   * - senaite.databox
     - 1.5.0
     - 1500
     - GPL-2.0
     - `GitHub <https://github.com/senaite/senaite.databox>`__
   * - bika.extras
     - 1.0.5
     - 1.0.5
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/bika.extras/tree/749cd04322f6c53af7df7416bafdfc7661ec3627>`__
   * - bika.reports
     - 1.0.1
     - 1.0.1
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/bika.reports/tree/562a20c9eb3a942e5cc5b9ea0bb20552604d5bc0>`__
   * - bika.ui
     - 1.0.2
     - 1.0.3
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/bika.ui/tree/de29e8c342cbc1fbd4d392fd1b379ed61a4b0ffd>`__
   * - senaite.instruments
     - 1.0.0
     - 1000
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/senaite.instruments/tree/cf620387b62648d857adebaf3188d6b6a6eeefbd>`__
   * - senaite.receivedemail
     - 1.0
     - 1000
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/senaite.receivedemail/tree/444d7e76083bc03cd01fa110e63acb50c0cd42e7>`__
   * - senaite.sampleimporter
     - 1.0.1
     - 1.0.1
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/senaite.sampleimporter/tree/12e1978eff016d792ad75f5f84f36a07c47e4c60>`__
   * - senaite.samplepointlocations
     - 1.0.2
     - 1.0.2
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/senaite.samplepointlocations/tree/6d1652ac18aed4978992c564ea04c1b533dc5158>`__
   * - bika.coa
     - 2.7.2
     - 2.7.2
     - GPL-2.0
     - `GitHub <https://github.com/bikalims/bika.coa/tree/e335503d125443b2475302110caf6411749187db>`__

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
