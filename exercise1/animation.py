import pyvista as pv
import numpy as np
from netCDF4 import Dataset

pv.global_theme.allow_empty_mesh = True

nc = Dataset("data/a1_xy.000.nc")
theta: np.ma.MaskedArray = nc["theta_xy"][:]  # (time, z, y, x)
time = nc["time"][:]

nz, ny, nx = theta.shape[1:]

grid = pv.ImageData()
grid.dimensions = (nx, ny, nz)  # (x,y,z)
grid.spacing = (1, 1, 1)

plotter = pv.Plotter(window_size=[1920, 1920])
plotter.open_movie("./outputs/xy_cross_section.mp4", framerate=10)

plotter.camera.position = (nx * 2, ny * 2, nz * 2)
plotter.camera.focal_point = (nx / 2, ny / 2, 0)
# plotter.camera.up = (0, 0, 1)

# 先构造第 0 帧
grid.point_data["theta"] = theta[0].transpose((2, 1, 0)).ravel(order="F")
iso_vals = np.arange(300.3, 301.2, 0.1)
contour = grid.contour(iso_vals)

# 创建一次 mesh
actor = plotter.add_mesh(
    contour,
    opacity=[0.1, 0.3, 0.5, 0.7, 0.9],
    smooth_shading=True,
    clim=[300.3, 300.9],
    cmap="bwr"
)

text_actor = plotter.add_text(
    f"t = {int(time[0])} s",
    font_size=12,
    position='lower_left',
    color="black"
)

plotter.write_frame()

# 后续帧只更新 contour → 不重新 add_mesh
for t in range(1, theta.shape[0]):
    grid.point_data["theta"] = theta[t].transpose((2, 1, 0)).ravel(order="F")
    new_contour = grid.contour(iso_vals)

    actor.mapper.SetInputData(new_contour)   # 替换 contour 数据，不重新创建 actor
    text_actor.SetText(0, f"t = {int(time[t])} s")
    plotter.render()
    plotter.write_frame()

# for t in range(theta.shape[0]):
#     plotter.clear()
#     grid.point_data["theta"] = theta[t].transpose((2, 1, 0)).ravel(order="F")
#     contour = grid.contour(np.arange(300.3, 301.2, 0.1))  # 等值面值可调
#     plotter.add_mesh(
#         contour,
#         opacity=[0.1, 0.3, 0.5, 0.7, 0.9],
#         show_scalar_bar=False,   # 避免挤占绘图区
#         smooth_shading=True,
#         # scalar_bar_args={"location": "right"},
#         # clim=[300.3, 301.2]
#     )
#     plotter.write_frame()

plotter.close()
