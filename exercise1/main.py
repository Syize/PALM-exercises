import xarray as xr
from netCDF4 import Dataset
import numpy as np


if __name__ == '__main__':
    dataset = xr.open_dataset("./data/a1_xy.000.nc")
    theta = dataset["theta_xy"]
    
    print(theta.coords)
    print(theta[0, -1, :, :].data)
    print(theta[0, -5, :, :].data)
