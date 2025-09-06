genre_map = {
    "Bob Marley": "Reggae_Jamaica",
    "Vybz Kartel": "Dancehall_Jamaica",
    "Winky D": "Dancehall_Zimbabwe",
    "Jah Prayzah": "Reggae_Zimbabwe",
    "Shatta Wale": "Dancehall_Ghana",
    "Stonebwoy": "Reggae_Ghana",
    "Patoranking": "Dancehall_Nigeria",
    "Burna Boy": "Reggae_Nigeria"
}

def classify(title):
    for artist in genre_map:
        if artist.lower() in title.lower():
            return genre_map[artist]
    return "Unclassified"

# Example usage
title = "Burna Boy - Ye"
print("Genre:", classify(title))
