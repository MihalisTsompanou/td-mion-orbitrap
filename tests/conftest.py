import pytest
import numpy as np
import pandas as pd

from td_mion_orbitrap.spectrum import remove_blank_spectrum, extract_peaks
from td_mion_orbitrap.integration import integrate_thermogram

@pytest.fixture
def triangle_df():
    # Simple triangle for integration: RT 0→1→2 with intensities 0→1→0
    return pd.DataFrame({'RT': [0,1,2], 'int_blank_corr': [0,1,0]})

@pytest.fixture
def toy_spec():
    # A tiny blank-removed spectrum for peak testing
    df = pd.DataFrame({
        'mz': [50, 60, 70, 80, 90],
        'int_blank_removed': [10, 50, 10, 100, 10]
    })
    return df

@pytest.fixture
def toy_spectra():
    # Two toy scans for extract_combined_spectrum tests
    # Could import average_spectrum if that function exists
    from kmd import average_spectrum
    class Dummy:
        def __init__(self, mz, i):
            self.mz = mz; self.i = i
    specs = [
        (0.1, np.array([50,60,70]), np.array([1,2,3])),
        (0.2, np.array([50,60,70]), np.array([2,3,4]))
    ]
    # average_spectrum should give intensities [1.5,2.5,3.5]
    return specs
