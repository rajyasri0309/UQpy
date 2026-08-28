from typing import Union

import scipy.stats as stats
from beartype import beartype

from UQpy.distributions.baseclass import DistributionContinuous1D

class Triangle(DistributionContinuous1D):
    #@beartype
    def __init__(self, c, loc, scale, ordered_parameters = ("c", "loc", "scale")):

        self._construct_from_scipy(scipy_name = stats.triang, c=c, loc=loc, scale=scale)
