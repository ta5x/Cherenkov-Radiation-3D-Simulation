# Cherenkov-Radiation-3D-Simulation
This project simulates a neutrino travelling through a three-dimensional array of Digital Optical Modules (DOMs). It uses the Cherenkov angle (40.2°) to identify which DOMs lie approximately along the Cherenkov emission cone as the particle moves through the detector. It uses python, numpy, matplotlib, math and random.

### Physics and Methodology:
1) Generated 1,000 DOMs in a grid.
2) Assigned a random direction and speed to an incoming nuetrino.
3) Assigned a random point in the grid for the nuetrino to interact.
4) Checked which DOMs would get triggered by the Cherenkov radiation, using cherenkov angle in ice, at increments of dt=0.5.
5) Plotted the cherenkov cone at each instant of time that it trigegrs one or more DOM.
6) Plotted a line along the trajectory of the particle.

### Limitations:
1) Assumes that the neutrino will produce a muon.
2) Assumes the deceleration of the muon to be negligible, takes constant speed.
3) This is an introductory geometric simulation. It does not yet account for photon propagation time, scattering, absorption or detector response.

### Project Status:
This is an early-stage educational project. Will refine and remove redundancy as I get more familiar with python.

### Sample Output
![Sample Output- Direction of the neutrino and The point of collision](dir_col.png)
![Sample Output- 3D projection](3D_PROJECTION-2.png)

