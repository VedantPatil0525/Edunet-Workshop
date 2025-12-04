def calculate_carbon_footprint(energy_consumption, emmission_factor, total_waste, ef_w):
  ec_cf = energy_consumption * emmission_factor
  tw_cf = total_waste * ef_w
  return ec_cf + tw_cf

calculate_carbon_footprint(1000, 0.475, 6800, 0.92)

