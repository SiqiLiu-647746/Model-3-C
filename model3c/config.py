"""
Model 3-C Configuration

All physical parameters are centralized here.
"""


# ============================
# Folding kinetics parameters
# ============================

# baseline folding rate
# unit: s^-1
K_BASE = 0.1


# contact order coefficient
# controls how strongly CO slows folding
BETA = 0.5



# ============================
# Aggregation / competition
# ============================

# competition penalty coefficient
K_AGG = 0.1



# ============================
# Safe translation window
# ============================

# default structural accommodation time
T_SAFE = 2.0



# numerical stability
EPSILON = 1e-12