# -*- coding: utf-8 -*-
from copy import copy

from plone.z3cform.fieldsets.extensible import FormExtender

from bika.aquaculture.config import _


class AquacultureLabels(FormExtender):
    """Change labels on the current form without mutating global schemas."""

    labels = {
        "Method": {"method_id": _(u"Protocol"),
                   "method_document": _(u"Protocol Document")},
        "SamplePoint": {"sample_types": _(u"Specimen Types"),
                        "sample_point_id": _(u"Pond ID"),
                        "sample_point_location": _(u"Animal Location")},
        "SamplePointLocation": {
            "sample_point_location_id": _(u"Animal Location ID")},
    }

    def update(self):
        labels = self.labels.get(getattr(self.form, "portal_type", None))
        if not labels:
            return
        for name, field in self.form.fields.items():
            label = labels.get(name.split(".")[-1])
            if label:
                field.field = copy(field.field)
                field.field.title = label
