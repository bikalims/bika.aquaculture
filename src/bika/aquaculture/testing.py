# -*- coding: utf-8 -*-
import transaction
from senaite.core.tests.layers import BASE_LAYER_FIXTURE
from plone.app.robotframework.testing import REMOTE_LIBRARY_BUNDLE_FIXTURE
from plone.app.testing import (
    applyProfile,
    FunctionalTesting,
    IntegrationTesting,
    PloneSandboxLayer,
)
from plone.testing import z2

import bika.aquaculture


class BikaAquacultureLayer(PloneSandboxLayer):

    defaultBases = (BASE_LAYER_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        import bika.coa
        import bika.extras
        import senaite.samplepointlocations

        self.loadZCML(package=bika.extras)
        self.loadZCML(package=senaite.samplepointlocations)
        self.loadZCML(package=bika.coa)
        self.loadZCML(package=bika.aquaculture)

    def setUpPloneSite(self, portal):
        applyProfile(portal, "bika.aquaculture:default")
        transaction.commit()


BIKA_AQUACULTURE_FIXTURE = BikaAquacultureLayer()


BIKA_AQUACULTURE_INTEGRATION_TESTING = IntegrationTesting(
    bases=(BIKA_AQUACULTURE_FIXTURE,),
    name="BikaAquacultureLayer:IntegrationTesting",
)


BIKA_AQUACULTURE_FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(BIKA_AQUACULTURE_FIXTURE,),
    name="BikaAquacultureLayer:FunctionalTesting",
)


BIKA_AQUACULTURE_ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(
        BIKA_AQUACULTURE_FIXTURE,
        REMOTE_LIBRARY_BUNDLE_FIXTURE,
        z2.ZSERVER_FIXTURE,
    ),
    name="BikaAquacultureLayer:AcceptanceTesting",
)
