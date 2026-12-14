# -*- coding: utf-8 -*-
from Acquisition import aq_base
from Products.Archetypes.annotations import AT_ANN_STORAGE
from plone.app.textfield.value import RichTextValue
from senaite.core.migration.migrator import ATTRIBUTE_STORAGE
from zope.annotation.interfaces import IAnnotations

from bika.aquaculture.config import PROFILE_ID
from bika.aquaculture.extenders.laboratory import ILaboratoryDisclaimer
from bika.lims import api


def upgrade_1_0_2(tool):
    """Restore the old COADisclamer field after core migrates Laboratory."""
    portal = tool.aq_inner.aq_parent
    lab = portal.setup.laboratory
    if not api.is_dexterity_content(lab):
        raise RuntimeError("Upgrade the core Laboratory to Dexterity first")
    tool.runImportStepFromProfile(PROFILE_ID, "typeinfo", run_dependencies=False)
    if getattr(aq_base(lab), "coa_disclaimer", None) is not None:
        return
    raw = IAnnotations(lab).get(ATTRIBUTE_STORAGE, {})
    annotations = raw.get("__annotations__", {})
    value = annotations.get(AT_ANN_STORAGE + "-COADisclamer")
    if value is None:
        value = raw.get("COADisclamer")
    if value is None:
        return
    if hasattr(value, "getRaw"):
        value = value.getRaw()
    if not isinstance(value, RichTextValue):
        value = RichTextValue(api.safe_unicode(value), "text/html",
                              "text/x-html-safe")
    ILaboratoryDisclaimer(lab).coa_disclaimer = value
