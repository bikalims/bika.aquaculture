# -*- coding: utf-8 -*-
from plone.app.textfield import RichText
from plone.autoform.interfaces import IFormFieldProvider
from plone.supermodel import model
from zope.interface import provider

from bika.aquaculture.config import _

BEHAVIOR = "bika.aquaculture.laboratory_disclaimer"


@provider(IFormFieldProvider)
class ILaboratoryDisclaimer(model.Schema):
    """Keep the rich text directly on the laboratory."""

    coa_disclaimer = RichText(
        title=_(u"COA Disclaimer"),
        required=False,
        default_mime_type="text/html",
        output_mime_type="text/x-html-safe",
    )
