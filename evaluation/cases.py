"""Hand-labelled test cases. Add your own to make the scores more meaningful."""

# (city, query, the one relevant place). Queries avoid copying the descriptions.
RETRIEVAL = [
    ("Delhi", "somewhere green to stroll", "Lodhi Garden"),
    ("Delhi", "cheap local eats in a busy bazaar", "Chandni Chowk"),
    ("Mumbai", "ancient carvings on an island", "Elephanta Caves"),
    ("Mumbai", "evening walk by the ocean", "Marine Drive"),
    ("Kolkata", "a place to pray by the river", "Dakshineswar Temple"),
    ("Kolkata", "dinner and nightlife", "Park Street"),
    ("Bengaluru", "plants and flowers", "Lalbagh"),
    ("Bengaluru", "where kings lived", "Bangalore Palace"),
    ("Goa", "swim and sunbathe", "Palolem Beach"),
    ("Goa", "old church architecture", "Basilica of Bom Jesus"),
    ("Jaipur", "buy gems and fabrics", "Johari Bazaar"),
    ("Jaipur", "hilltop fortress", "Amber Fort"),
    ("Kochi", "traditional dance show", "Kathakali Centre"),
    ("Kochi", "sand and sea away from crowds", "Cherai Beach"),
    ("Varanasi", "Buddhist history", "Sarnath"),
    ("Varanasi", "boat ride at dawn", "Assi Ghat"),
]

# tools: {tool name: arguments that must be correct}. Empty means no tool call.
AGENT = [
    {"query": "Find flights from Kolkata to Goa under 6000.",
     "tools": {"search_flights": {"origin": "Kolkata", "destination": "Goa", "max_price": 6000}}},
    {"query": "Show 4 star or better hotels in Jaipur.",
     "tools": {"search_hotels": {"city": "Jaipur", "min_stars": 4}}},
    {"query": "Hotels in Kochi below 3000 per night.",
     "tools": {"search_hotels": {"city": "Kochi", "max_price": 3000}}},
    {"query": "What heritage sites can I visit in Delhi?",
     "tools": {"search_places": {"city": "Delhi"}}},
    {"query": "Plan 2 days in Goa from Mumbai. I like beaches. Hotel under 5000.",
     "tools": {"search_places": {"city": "Goa"},
               "search_hotels": {"city": "Goa", "max_price": 5000},
               "search_flights": {"origin": "Mumbai", "destination": "Goa"}}},
    {"query": "I need a flight from Delhi to Varanasi.",
     "tools": {"search_flights": {"origin": "Delhi", "destination": "Varanasi"}}},
    {"query": "Plan a trip for me.", "tools": {}},
    {"query": "What is 12 times 8?", "tools": {}},
]
