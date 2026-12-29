import numpy as np
from scipy import constants as const 

# Here, the useful physical constants and derived quantities are defined in SI unites. 
# These values will be consistently used throughout the project timeline including both backend and frontend

#####################
#Numerical Constants#
#####################

HBAR_SI=const.hbar      #1.0546e-34 J*s
MASS_e = const.m_e   #9.109e-31 kg
EV_to_J= const.eV    #1.602e-19 J

################
#Length Scaling#
################

L0= 1.0e-9 # 1 nm 

#########################
#Derived phsycial states#
#########################

E0_J= (HBAR_SI**2)/ (MASS_e*L0**2) #Energy scale in Joules
E0_eV= E0_J/ EV_to_J            #Energy scale in eV
T0_S= (MASS_e*L0**2)/ HBAR_SI      #Time scale in seconds 
K0= 1.0/ L0                     # Wavevector scale in m^-1

############################
#Dimensionless solver units#
############################

HBAR= 1.0
MASS= 1.0

########################
# 2D Simulation Grid   #
########################

NX = 128
NY = 128

X_MIN, X_MAX = -10.0, 10.0
Y_MIN, Y_MAX = -10.0, 10.0

x = np.linspace(X_MIN, X_MAX, NX, endpoint=False)
y = np.linspace(Y_MIN, Y_MAX, NY, endpoint=False)

dx = x[1] - x[0]
dy = y[1] - y[0]

X, Y = np.meshgrid(x, y, indexing="ij")

########################
# Time Stepping        #
########################

dt = 0.01

########################
# Default Wave Packet  #
########################

X0 = -4.0
Y0 = 0.0

KX0 = 4.0
KY0 = 0.0

SIGMA_X = 1.0
SIGMA_Y = 1.0
