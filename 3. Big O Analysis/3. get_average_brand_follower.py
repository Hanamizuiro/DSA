def get_avg_brand_followers(all_handles: list[list[str]], brand_name: str) -> float:
    if not all_handles:
        return 0.0
    count = 0
    for influencer in all_handles:
        for handle in influencer:
            if brand_name in handle:
                count += 1 
    return float(count) / len(all_handles)