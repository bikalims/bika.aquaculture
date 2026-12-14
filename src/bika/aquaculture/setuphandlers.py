# -*- coding: utf-8 -*-

from Products.CMFPlone.interfaces import INonInstallable
from zope.interface import implementer

from bika.aquaculture.config import _
from bika.aquaculture.config import PROFILE_ID
from bika.aquaculture.config import logger
from bika.lims import api
from senaite.core.setuphandlers import add_dexterity_items

from bika.aquaculture.extenders.laboratory import BEHAVIOR


@implementer(INonInstallable)
class HiddenProfiles(object):
    def getNonInstallableProfiles(self):
        """Hide uninstall profile from site-creation and quickinstaller."""
        return [
            "bika.aquaculture:uninstall",
        ]


def post_install(context):
    """Post install script"""
    # Do something at the end of the installation of this package.
    logger.info("BIKA.AQUACULTURE post install handler [BEGIN]")
    profile_id = PROFILE_ID
    context = context._getImportContext(profile_id)
    portal = context.getSite()
    setup(portal)
    add_dexterity_setup_items(portal)


def uninstall(context):
    """Uninstall script"""
    fti = context.aq_inner.aq_parent.portal_types.get("Laboratory")
    if fti is not None:
        fti.behaviors = tuple(b for b in fti.behaviors if b != BEHAVIOR)


def add_dexterity_setup_items(portal):
    """Adds the Dexterity Container in the Setup Folder

    N.B.: We do this in code, because adding this as Generic Setup Profile in
          `profiles/default/structure` flushes the contents on every import.
    """
    # Tuples of ID, Title, FTI
    items = [
        (
            "purpose_of_testing_folder",
            "Purpose of Testing",
            "PurposeOfTestingFolder",
        ),
        ("payment_method_folder", "Payment Methods", "PaymentMethodFolder"),
        ("species_folder", "Species", "SpeciesFolder"),
        ("life_stage_folder", "Life Stages", "LifeStageFolder"),
    ]
    setup = api.get_setup()
    add_dexterity_items(setup, items)


def setup(portal):
    # Batches
    senaite_setup = api.get_senaite_setup()
    batches = portal["batches"]
    batches.title = _("Cases")
    batches.reindexObject()

    # pt
    pt = api.get_tool("portal_types", context=portal)
    # Batch
    fti = pt.get("Batch")
    fti.title = _("Case")

    # Batch Label
    fti = pt.get("BatchLabel")
    fti.title = _("Case Label")
    portal["setup"]["batchlabels"].setTitle("Case Labels")

    # Methods
    methods = senaite_setup.methods
    methods.title = "Protocols"
    methods.reindexObject()
    # Method
    fti = pt.get("Method")
    fti.title = _("Protocol")

    # Client
    fti = pt.get("Client")
    actions = fti.listActions()
    for idx, action in enumerate(actions):
        if action.title == "Batches":
            action.title = _("Cases")
        if action.title == "Sample Points":
            action.title = _("Ponds")
        if action.title == "Sample Point Locations":
            action.title = _("Animal Locations")
        if action.title == "SamplePointLocations":
            action.title = _("Animal Locations")
        if action.title == "Pond Locations":
            action.title = _("Animal Locations")

    # Sample Types
    senaite_setup.sampletypes.setTitle("Specimen Types")
    fti = pt.get("SampleType")
    fti.title = _("Specimen Type")

    # Sample Points
    senaite_setup.samplepoints.setTitle("Ponds")
    fti = pt.get("SamplePoint")
    fti.title = _("Pond")

    # SamplePointLocation
    fti = pt.get("SamplePointLocation")
    actions = fti.listActions()
    for idx, action in enumerate(actions):
        if action.title == "Sample Point Locations":
            action.title = _("Animal Locations")
        if action.title == "SamplePointLocations":
            action.title = _("Animal Locations")

    logger.info("BIKA.AQUACULTURE setup [DONE]")
