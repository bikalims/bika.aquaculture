# -*- coding: utf-8 -*-
"""Setup tests for this package."""
from bika.aquaculture.testing import (
    BIKA_AQUACULTURE_INTEGRATION_TESTING,
)  # noqa: E501
from plone import api
from plone.app.testing import setRoles, TEST_USER_ID

import unittest


try:
    from Products.CMFPlone.utils import get_installer
except ImportError:
    get_installer = None


class TestSetup(unittest.TestCase):
    """Test that bika.aquaculture is properly installed."""

    layer = BIKA_AQUACULTURE_INTEGRATION_TESTING

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        if get_installer:
            self.installer = get_installer(self.portal, self.layer["request"])
        else:
            self.installer = api.portal.get_tool("portal_quickinstaller")

    def test_product_installed(self):
        """Test if bika.aquaculture is installed."""
        self.assertTrue(self.installer.isProductInstalled("bika.aquaculture"))

    def test_browserlayer(self):
        """Test that IBikaAquacultureLayer is registered."""
        from bika.aquaculture.interfaces import IBikaAquacultureLayer
        from plone.browserlayer import utils

        self.assertIn(IBikaAquacultureLayer, utils.registered_layers())


class TestUninstall(unittest.TestCase):

    layer = BIKA_AQUACULTURE_INTEGRATION_TESTING

    def setUp(self):
        self.portal = self.layer["portal"]
        if get_installer:
            self.installer = get_installer(self.portal, self.layer["request"])
        else:
            self.installer = api.portal.get_tool("portal_quickinstaller")
        roles_before = api.user.get_roles(TEST_USER_ID)
        setRoles(self.portal, TEST_USER_ID, ["Manager"])
        self.installer.uninstallProducts(["bika.aquaculture"])
        setRoles(self.portal, TEST_USER_ID, roles_before)

    def test_product_uninstalled(self):
        """Test if bika.aquaculture is cleanly uninstalled."""
        self.assertFalse(self.installer.isProductInstalled("bika.aquaculture"))

    def test_browserlayer_removed(self):
        """Test that IBikaAquacultureLayer is removed."""
        from bika.aquaculture.interfaces import IBikaAquacultureLayer
        from plone.browserlayer import utils

        self.assertNotIn(IBikaAquacultureLayer, utils.registered_layers())


class TestAquaculture(unittest.TestCase):
    layer = BIKA_AQUACULTURE_INTEGRATION_TESTING

    def setUp(self):
        from bika.aquaculture.interfaces import IBikaAquacultureLayer
        from bika.lims import api as lims
        from zope.interface import alsoProvides
        from zope.interface import noLongerProvides

        self.portal = self.layer["portal"]
        setRoles(self.portal, TEST_USER_ID, ["Manager", "LabManager"])
        self.request = lims.get_request()
        if not IBikaAquacultureLayer.providedBy(self.request):
            alsoProvides(self.request, IBikaAquacultureLayer)
            self.addCleanup(noLongerProvides, self.request, IBikaAquacultureLayer)

    def test_setup_catalog_and_workflows(self):
        from bika.lims import api as lims
        from senaite.core.catalog import SETUP_CATALOG
        catalog = self.portal[SETUP_CATALOG]
        for folder, kind, title in [
                ("species_folder", "Species", "Tilapia"),
                ("life_stage_folder", "LifeStage", "Juvenile"),
                ("purpose_of_testing_folder", "PurposeOfTesting", "Health"),
                ("payment_method_folder", "PaymentMethod", "Account")]:
            container = self.portal.bika_setup[folder]
            obj = lims.create(container, kind, title=title)
            self.assertEqual(title, obj.Title())
            self.assertEqual("active", lims.get_review_status(obj))
            self.assertIn(obj.UID(), [b.UID for b in catalog(portal_type=kind)])

    def test_protocol_and_pond_forms(self):
        from senaite.core.browser.dexterity.add import DefaultAddForm
        from senaite.core.content.method import IMethodSchema
        original = IMethodSchema["method_id"].title
        for folder, kind, expected in [
                ("methods", "Method", {"method_id": "Protocol",
                                       "method_document": "Protocol Document"}),
                ("samplepoints", "SamplePoint",
                 {"sample_types": "Specimen Types", "sample_point_id": "Pond ID",
                  "sample_point_location": "Animal Location"})]:
            form = DefaultAddForm(self.portal.setup[folder], self.request,
                                  self.portal.portal_types[kind])
            form.updateFields()
            labels = {k.split(".")[-1]: v.field.title
                      for k, v in form.fields.items()}
            for key, title in expected.items():
                self.assertEqual(title, labels[key])
        self.assertEqual(original, IMethodSchema["method_id"].title)

    def test_disclaimer_upgrade(self):
        from bika.aquaculture.extenders.laboratory import ILaboratoryDisclaimer
        from bika.aquaculture.upgrade import upgrade_1_0_2
        from Products.Archetypes.annotations import AT_ANN_STORAGE
        from senaite.core.migration.migrator import get_attribute_storage
        lab = self.portal.setup.laboratory
        self.assertTrue(ILaboratoryDisclaimer.providedBy(lab))
        from bika.aquaculture.extenders.laboratory import BEHAVIOR
        fti = self.portal.portal_types["Laboratory"]
        fti.behaviors = tuple(b for b in fti.behaviors if b != BEHAVIOR)
        storage = get_attribute_storage(lab)
        storage["__annotations__"] = {
            AT_ANN_STORAGE + "-COADisclamer": b"<p>Original</p>"}
        upgrade_1_0_2(self.portal.portal_setup)
        self.assertIn("Original", lab.coa_disclaimer.output)
        storage["__annotations__"] = {
            AT_ANN_STORAGE + "-COADisclamer": b"replacement"}
        upgrade_1_0_2(self.portal.portal_setup)
        self.assertIn("Original", lab.coa_disclaimer.output)
        self.assertEqual(1, fti.behaviors.count(BEHAVIOR))

    def test_report_template(self):
        from pkg_resources import resource_filename
        from Products.PageTemplates.PageTemplate import PageTemplate
        path = resource_filename("bika.aquaculture", "reports/AquaCultureMulti.pt")
        template = PageTemplate()
        with open(path) as stream:
            template.write(stream.read().decode("utf-8"))
        self.assertFalse(template._v_errors, template._v_errors)

    def test_sample_fields(self):
        from bika.lims import api as lims
        from bika.lims.utils.analysisrequest import create_analysisrequest
        from DateTime import DateTime
        client = lims.create(self.portal.clients, "Client", Name="Lake",
                             ClientID="LAKE")
        contact = lims.create(client, "Contact", Firstname="Ana", Lastname="Lake")
        setup = self.portal.setup
        specimen = lims.create(setup.sampletypes, "SampleType", title="Fish",
                               Prefix="F")
        location = lims.create(client, "SamplePointLocation", title="Farm A")
        pond = lims.create(location, "SamplePoint", title="Pond 1")
        self.assertEqual([location.UID()], pond.sample_point_location)
        purpose = lims.create(self.portal.bika_setup.purpose_of_testing_folder,
                              "PurposeOfTesting", title="Screening")
        batch = lims.create(self.portal.batches, "Batch", Client=client.UID(),
                            ClientBatchID="Case 1", Sampler=TEST_USER_ID,
                            PurposeOfTesting=[purpose.UID()])
        species = lims.create(self.portal.bika_setup.species_folder,
                              "Species", title="Tilapia")
        stage = lims.create(self.portal.bika_setup.life_stage_folder,
                            "LifeStage", title="Juvenile")
        values = dict(Client=client.UID(), Contact=contact.UID(),
                      DateSampled=DateTime().strftime("%Y-%m-%d"),
                      ClientSampleID="Fish 1", SampleType=specimen.UID(),
                      SamplePoint=pond.UID(), Species=species.UID(),
                      Batch=batch.UID(), SamplePointLocation=location.UID(),
                      LifeStage=stage.UID(), PoolID="001")
        category = lims.create(setup.analysiscategories, "AnalysisCategory",
                               title="Chemistry")
        service = lims.create(self.portal.bika_setup.bika_analysisservices,
                              "AnalysisService", title="pH", Category=category,
                              Keyword="PH", ShortTitle="pH")
        sample = create_analysisrequest(client, self.request, values,
                                        [service.UID()])
        self.assertEqual(location.UID(), sample.getSamplePointLocation().UID())
        self.assertEqual(pond.UID(), sample.getSamplePoint().UID())
        for name, obj in (("Species", species), ("LifeStage", stage)):
            field = sample.getField(name)
            self.assertEqual(obj.UID(), field.get(sample).UID())
        self.assertEqual("001", sample.getField("PoolID").get(sample))
        sample.getField("PoolID").set(sample, "002")
        self.assertEqual("002", sample.getField("PoolID").get(sample))
        values.pop("Batch")
        values["ClientSampleID"] = "Fish 2"
        unassigned = create_analysisrequest(client, self.request, values,
                                            [service.UID()])
        self.assertFalse(unassigned.getBatch())
        self.render_report(sample, unassigned)

    def assert_hidden_coa(self, html):
        from bs4 import BeautifulSoup
        nodes = BeautifulSoup(html, "html.parser").find_all(
            attrs={"name": "coa_num"})
        self.assertEqual(len(nodes), 1)
        self.assertTrue(nodes[0].get_text(strip=True))
        self.assertEqual(nodes[0]["style"], "display:none")

    def render_report(self, sample, unassigned):
        from base64 import b64decode
        from plone.namedfile.file import NamedBlobImage
        from bika.coa.interfaces import IBikaCOALayer
        from senaite.impress.publishview import PublishView
        from bika.lims.workflow import doActionFor
        from pkg_resources import resource_filename
        from plone.app.textfield.value import RichTextValue
        from zope.interface import alsoProvides, noLongerProvides
        self.portal.bika_setup.setSelfVerificationEnabled(True)
        doActionFor(sample, "receive")
        for analysis in sample.getAnalyses(full_objects=True):
            analysis.setResult(7)
            doActionFor(analysis, "submit")
            doActionFor(analysis, "verify")
        self.portal.setup.laboratory.coa_disclaimer = RichTextValue(
            u"<p>Farm disclaimer</p>", "text/html", "text/x-html-safe")
        if not IBikaCOALayer.providedBy(self.request):
            alsoProvides(self.request, IBikaCOALayer)
            self.addCleanup(noLongerProvides, self.request, IBikaCOALayer)
        view = PublishView(sample, self.request)
        model = view.to_model(sample.UID())
        path = resource_filename("bika.aquaculture", "reports/AquaCultureMulti.pt")
        html = view.render_multi_report([model], path, "A4", "portrait")
        self.assert_hidden_coa(html)
        for text in ("Farm disclaimer", "Farm A", "Screening", "Tilapia",
                     "Pond 1", "Fish 1"):
            self.assertIn(text, html)

        lab = self.portal.setup.laboratory
        lab.setLaboratoryAccredited(True)
        lab.setAccreditationBodyLogo(NamedBlobImage(
            data=b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4"
                "2mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="),
            filename=u"accreditation.png", contentType="image/png"))
        html = view.render_multi_report([model], path, "A4", "landscape")
        logo_url = lab.absolute_url() + "/@@images/accreditation_body_logo"
        self.assertIn('src="%s"' % logo_url, html)

        lab.setAccreditationBodyLogo(None)
        html = view.render_multi_report([model], path, "A4", "landscape")
        self.assertIn("AccreditationBodyLogo.png", html)
        self.assertNotIn(logo_url, html)

        other = view.to_model(unassigned.UID())
        for group in ([other], [model, other], [other, model]):
            html = view.render_multi_report(group, path, "A4", "landscape")
            self.assert_hidden_coa(html)
            self.assertIn("Samples are not from the same Case", html)
            self.assertNotIn("Samples are not from the same Animal Location",
                             html)
            self.assertNotIn("Final Report", html)
