from parsehs3header import parse_hs3_header

filepath = '/Users/vishalpanchal/Desktop/PhD/Data/Chirp beads/20250513/20h13m55s__S3_1000.000_Chirp_65/F_Curve_Chirp_S3_1000_f1_10_f2_200000_1.tdms'
file_metadata = parseHS3header(filepath)
print(file_metadata)
