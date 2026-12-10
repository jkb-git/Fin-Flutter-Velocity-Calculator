VERBOSE = 1    # '0' only prints final results; 1 prints intermediate results
# Inputs to be provided
Units = "Imperial" # "Imperial" = inches,feet,psi,deg.F; "SI" = cm,meters,KPa,deg.C
# Input provided below must match selection above
# Rocket and Launch Site Specs
MaxV = 619         # maximum predicted rocket velocity
AMaxV = 1851       # predicted altitude at predicted maximum rocket velocity (AGL)
LSA = 4500          # launch site altitude (ASL)
TLS = 65            # Launch site temp (Fahrenheit or Centigrade, per selected units)
PLS = 30*0.491154   # Launch site pressure (psi or KPa); 30 inHg converted to psi
DEF = "DST"         # Use Default Sea-Level T&P ("DST") or Launch Site T&P ("LST")
#Fin Specs
Thickness = 0.25  # Fin Thickness
TC = -1              # TC = 0 for triangular fin; if TC == -1, calculate TC/Pseudo TC)
RC = 9.8            # Root Chord length
Height = 4.5          # Fin Height
GE = 89000         # Shear Modulus
T2T  = "NO"         # Tip-to-Tip reinforcing present? "YES" or "NO"
Fin_Vertex_File_Name = "peregrinefins.csv" # Name of csv file output from OpenRocket
# End of Inputs

