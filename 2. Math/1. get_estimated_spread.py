def get_estimated_spread(audiences_followers: list[int]) -> float:
    if not audiences_followers:
        return 0.0
    average_audience_followers =  sum(audiences_followers) / (len(audiences_followers))
    num_followers = len(audiences_followers)
    return average_audience_followers * (num_followers ** 1.2 )
    