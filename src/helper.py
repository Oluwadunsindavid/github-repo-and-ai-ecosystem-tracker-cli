def calculate_stars_to_forks_ratio(stars, forks):
    if forks == 0:
        return 0.0
    else:
        return round(stars / forks, 2)
