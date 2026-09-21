#!/usr/bin/env python3
"""Generate Spark Quest JSON assets."""
import json, random, hashlib
from pathlib import Path

OUT = Path("/workspace/spark-quest-android/app/src/main/assets")
OUT.mkdir(parents=True, exist_ok=True)
random.seed(42)

# --- Brand names for logos (1000+) ---
# Mix of well-known brand names (text only, no bitmaps) + synthetic kid-friendly brands
real_brands = [
    ("Google","tech"),("Apple","tech"),("Microsoft","tech"),("Amazon","retail"),("Netflix","media"),
    ("Spotify","media"),("Disney","media"),("Nike","sports"),("Adidas","sports"),("Puma","sports"),
    ("Under Armour","sports"),("Starbucks","food"),("McDonalds","food"),("Subway","food"),("Chipotle","food"),
    ("Target","retail"),("Walmart","retail"),("Costco","retail"),("IKEA","retail"),("Home Depot","retail"),
    ("Best Buy","retail"),("Uber","tech"),("Lyft","tech"),("Airbnb","travel"),("Expedia","travel"),
    ("Delta","travel"),("United","travel"),("Southwest","travel"),("Tesla","auto"),("Toyota","auto"),
    ("Honda","auto"),("Ford","auto"),("BMW","auto"),("Mercedes","auto"),("Volkswagen","auto"),
    ("Samsung","tech"),("Sony","tech"),("LG","tech"),("Intel","tech"),("Nvidia","tech"),
    ("Adobe","tech"),("Oracle","tech"),("IBM","tech"),("Cisco","tech"),("Dell","tech"),
    ("HP","tech"),("Lenovo","tech"),("Asus","tech"),("Acer","tech"),("Canon","tech"),
    ("Nikon","tech"),("GoPro","tech"),("Fitbit","tech"),("Garmin","tech"),("Xbox","games"),
    ("PlayStation","games"),("Nintendo","games"),("Roblox","games"),("Minecraft","games"),("Fortnite","games"),
    ("LEGO","toys"),("Hasbro","toys"),("Mattel","toys"),("Barbie","toys"),("Hot Wheels","toys"),
    ("Pepsi","drinks"),("Coca-Cola","drinks"),("Sprite","drinks"),("Fanta","drinks"),("Gatorade","drinks"),
    ("Red Bull","drinks"),("Dunkin","food"),("Dominos","food"),("Pizza Hut","food"),("KFC","food"),
    ("Taco Bell","food"),("Wendy's","food"),("Burger King","food"),("Chick-fil-A","food"),("Panera","food"),
    ("Whole Foods","retail"),("Trader Joe's","retail"),("CVS","retail"),("Walgreens","retail"),("Sephora","retail"),
    ("Ulta","retail"),("H&M","fashion"),("Zara","fashion"),("Gap","fashion"),("Old Navy","fashion"),
    ("Uniqlo","fashion"),("Forever 21","fashion"),("Nike Run","sports"),("Reebok","sports"),("New Balance","sports"),
    ("Converse","sports"),("Vans","fashion"),("Crocs","fashion"),("Ray-Ban","fashion"),("Oakley","sports"),
    ("Visa","finance"),("Mastercard","finance"),("PayPal","finance"),("Venmo","finance"),("Chase","finance"),
    ("Bank of America","finance"),("Wells Fargo","finance"),("American Express","finance"),("Discover","finance"),("Square","finance"),
    ("Twitter","social"),("Instagram","social"),("Facebook","social"),("TikTok","social"),("Snapchat","social"),
    ("YouTube","media"),("Twitch","media"),("Hulu","media"),("HBO","media"),("Paramount","media"),
    ("Warner Bros","media"),("Universal","media"),("Pixar","media"),("Marvel","media"),("DC Comics","media"),
    ("NASA","science"),("SpaceX","science"),("National Geographic","media"),("Discovery","media"),("PBS","media"),
    ("NPR","media"),("CNN","media"),("BBC","media"),("The New York Times","media"),("Washington Post","media"),
    ("FedEx","shipping"),("UPS","shipping"),("USPS","shipping"),("DHL","shipping"),("Amazon Prime","retail"),
    ("eBay","retail"),("Etsy","retail"),("Shopify","tech"),("WordPress","tech"),("Dropbox","tech"),
    ("Slack","tech"),("Zoom","tech"),("Skype","tech"),("WhatsApp","social"),("Telegram","social"),
    ("Discord","social"),("Reddit","social"),("Pinterest","social"),("LinkedIn","social"),("Tumblr","social"),
    ("Duolingo","edu"),("Khan Academy","edu"),("Coursera","edu"),("Udemy","edu"),("Quizlet","edu"),
    ("Scholastic","edu"),("Pearson","edu"),("Britannica","edu"),("Wikipedia","edu"),("BrainPOP","edu"),
    ("Crayola","toys"),("Sharpie","toys"),("Post-it","office"),("Scotch","office"),("3M","office"),
    ("Kleenex","home"),("Tide","home"),("Downy","home"),("Dawn","home"),("Lysol","home"),
    ("Clorox","home"),("Glad","home"),("Ziploc","home"),("Bounty","home"),("Charmin","home"),
    ("Crest","home"),("Colgate","home"),("Oral-B","home"),("Listerine","home"),("Band-Aid","home"),
    ("Advil","health"),("Tylenol","health"),("CVS Pharmacy","health"),("Rite Aid","health"),("Johnson & Johnson","health"),
    ("Nestle","food"),("Kraft","food"),("Heinz","food"),("Campbell's","food"),("General Mills","food"),
    ("Kellogg's","food"),("Cheerios","food"),("Lucky Charms","food"),("Frosted Flakes","food"),("Oreos","food"),
    ("Nabisco","food"),("Lay's","food"),("Doritos","food"),("Cheetos","food"),("Pringles","food"),
    ("Hershey's","food"),("M&M's","food"),("Snickers","food"),("KitKat","food"),("Twix","food"),
    ("Reese's","food"),("Skittles","food"),("Starburst","food"),("Jelly Belly","food"),("Haribo","food"),
    ("Ben & Jerry's","food"),("Haagen-Dazs","food"),("Baskin-Robbins","food"),("Dairy Queen","food"),("Cold Stone","food"),
    ("Yeti","outdoor"),("Patagonia","outdoor"),("The North Face","outdoor"),("Columbia","outdoor"),("REI","outdoor"),
    ("Coleman","outdoor"),("Osprey","outdoor"),("Hydro Flask","outdoor"),("CamelBak","outdoor"),("Keen","outdoor"),
    ("Jeep","auto"),("Chevy","auto"),("GMC","auto"),("Dodge","auto"),("Ram","auto"),
    ("Subaru","auto"),("Mazda","auto"),("Nissan","auto"),("Hyundai","auto"),("Kia","auto"),
    ("Porsche","auto"),("Ferrari","auto"),("Lamborghini","auto"),("Audi","auto"),("Volvo","auto"),
    ("Shell","energy"),("Exxon","energy"),("BP","energy"),("Chevron","energy"),("Tesla Energy","energy"),
    ("GE","tech"),("Siemens","tech"),("Bosch","tech"),("Philips","tech"),("Panasonic","tech"),
    ("Sharp","tech"),("Toshiba","tech"),("Fujitsu","tech"),("Hitachi","tech"),("Kyocera","tech"),
    ("Verizon","telecom"),("AT&T","telecom"),("T-Mobile","telecom"),("Sprint","telecom"),("Comcast","telecom"),
    ("Spectrum","telecom"),("Xfinity","telecom"),("DirectTV","media"),("Dish","media"),("Roku","media"),
    ("Fire TV","tech"),("Chromecast","tech"),("Apple TV","tech"),("Kindle","tech"),("Audible","media"),
    ("Prime Video","media"),("Apple Music","media"),("Pandora","media"),("iHeartRadio","media"),("SoundCloud","media"),
    ("Bandcamp","media"),("Vimeo","media"),("Dailymotion","media"),("Imgur","social"),("Flickr","social"),
    ("Behance","social"),("Dribbble","social"),("GitHub","tech"),("GitLab","tech"),("Bitbucket","tech"),
    ("Stack Overflow","tech"),("Medium","media"),("Substack","media"),("Quora","social"),("Goodreads","social"),
    ("Audible Kids","media"),("Epic Books","edu"),("ABCmouse","edu"),("Prodigy","edu"),("IXL","edu"),
    ("SplashLearn","edu"),("Mathletics","edu"),("Reading Eggs","edu"),("Starfall","edu"),("PBS Kids","edu"),
    ("National Geographic Kids","edu"),("Highlights","edu"),("Ranger Rick","edu"),("Time for Kids","edu"),("Scholastic News","edu"),
    ("American Girl","toys"),("Nerf","toys"),("Play-Doh","toys"),("Sculpey","toys"),("Mega Bloks","toys"),
    ("K'NEX","toys"),("Brio","toys"),("Thomas & Friends","toys"),("Paw Patrol","toys"),("Peppa Pig","toys"),
    ("Sesame Street","media"),("Dora","media"),("Bluey","media"),("Frozen","media"),("Moana","media"),
    ("Encanto","media"),("Coco","media"),("Toy Story","media"),("Finding Nemo","media"),("Inside Out","media"),
    ("Zootopia","media"),("Tangled","media"),("Brave","media"),("Up","media"),("Wall-E","media"),
    ("Monsters Inc","media"),("Cars","media"),("Incredibles","media"),("Soul","media"),("Luca","media"),
    ("Turning Red","media"),("Elemental","media"),("Wish","media"),("Mulan","media"),("Aladdin","media"),
    ("Lion King","media"),("Beauty and the Beast","media"),("Little Mermaid","media"),("Cinderella","media"),("Snow White","media"),
    ("Harry Potter","media"),("Star Wars","media"),("Indiana Jones","media"),("Jurassic Park","media"),("Avatar","media"),
    ("Pokemon","games"),("Mario","games"),("Zelda","games"),("Sonic","games"),("Pac-Man","games"),
    ("Tetris","games"),("Candy Crush","games"),("Angry Birds","games"),("Clash of Clans","games"),("Among Us","games"),
    ("Fall Guys","games"),("Animal Crossing","games"),("Stardew Valley","games"),("Terraria","games"),("Hearthstone","games"),
    ("Brawl Stars","games"),("Clash Royale","games"),("Subway Surfers","games"),("Temple Run","games"),("Fruit Ninja","games"),
    ("Cut the Rope","games"),("Monument Valley","games"),("Alto's Odyssey","games"),("Crossy Road","games"),("Flappy Bird","games"),
]

prefixes = ["Spark","Glow","Sunny","Berry","Cloud","Pixel","Nova","Luna","Star","Coral","Mint","Peach",
            "Daisy","Honey","Maple","Ocean","River","Forest","Meadow","Crystal","Rainbow","Magic",
            "Happy","Bright","Cosmic","Dream","Fairy","Jewel","Kitten","Panda","Bunny","Fox",
            "Owl","Swan","Rose","Lily","Tulip","Violet","Amber","Jade","Opal","Pearl",
            "Silver","Golden","Azure","Indigo","Scarlet","Crimson","Teal","Aqua","Blush","Lavender"]
suffixes = ["Labs","Works","Co","Studio","Shop","Cafe","Mart","Hub","World","Land","Park","Zone",
            "Box","Bag","Kit","Craft","Play","Learn","Quest","Fun","Kids","Club","Crew","Team",
            "House","Home","Nest","Den","Cove","Bay","Point","Place","Square","Street","Avenue","Lane",
            "Goods","Gear","Stuff","Things","Bits","Bites","Treats","Sweets","Books","Games"]
categories_extra = ["toys","food","tech","edu","fashion","sports","media","home","outdoor","games"]

pastel_colors = [
    "#FFB6C1","#FFC0CB","#FFDAB9","#FFE4B5","#FFFACD","#E0FFFF","#B0E0E6","#ADD8E6",
    "#E6E6FA","#DDA0DD","#F0E68C","#98FB98","#AFEEEE","#F5DEB3","#FFDEAD","#FFE4E1",
    "#FFF0F5","#F0FFF0","#F5F5DC","#E0BBE4","#FFDFD3","#C7CEEA","#B5EAD7","#FFDAC1",
    "#E2F0CB","#FF9AA2","#FFB7B2","#FFDAC1","#E2F0CB","#B5EAD7","#C7CEEA","#D4A5A5",
]

def monogram(name):
    parts = [p for p in name.replace("&"," ").replace("-"," ").split() if p]
    if len(parts) >= 2:
        return (parts[0][0] + parts[1][0]).upper()
    return name[:2].upper()

logos = []
seen = set()
for i, (name, cat) in enumerate(real_brands):
    key = name.lower()
    if key in seen: continue
    seen.add(key)
    c1 = pastel_colors[i % len(pastel_colors)]
    c2 = pastel_colors[(i+7) % len(pastel_colors)]
    logos.append({
        "id": f"logo_{len(logos)+1:04d}",
        "name": name,
        "category": cat,
        "primaryColor": c1,
        "secondaryColor": c2,
        "monogram": monogram(name),
    })

# Synthetic brands to reach 1000+
n = 0
while len(logos) < 1100:
    name = f"{random.choice(prefixes)} {random.choice(suffixes)}"
    key = name.lower()
    if key in seen: 
        n += 1
        if n > 5000: break
        continue
    seen.add(key)
    i = len(logos)
    logos.append({
        "id": f"logo_{i+1:04d}",
        "name": name,
        "category": random.choice(categories_extra),
        "primaryColor": pastel_colors[i % len(pastel_colors)],
        "secondaryColor": pastel_colors[(i+11) % len(pastel_colors)],
        "monogram": monogram(name),
    })

with open(OUT / "logos.json", "w") as f:
    json.dump(logos, f, indent=2)
print(f"logos: {len(logos)}")

# --- State capitals ---
capitals = [
    ("Alabama","Montgomery"),("Alaska","Juneau"),("Arizona","Phoenix"),("Arkansas","Little Rock"),
    ("California","Sacramento"),("Colorado","Denver"),("Connecticut","Hartford"),("Delaware","Dover"),
    ("Florida","Tallahassee"),("Georgia","Atlanta"),("Hawaii","Honolulu"),("Idaho","Boise"),
    ("Illinois","Springfield"),("Indiana","Indianapolis"),("Iowa","Des Moines"),("Kansas","Topeka"),
    ("Kentucky","Frankfort"),("Louisiana","Baton Rouge"),("Maine","Augusta"),("Maryland","Annapolis"),
    ("Massachusetts","Boston"),("Michigan","Lansing"),("Minnesota","Saint Paul"),("Mississippi","Jackson"),
    ("Missouri","Jefferson City"),("Montana","Helena"),("Nebraska","Lincoln"),("Nevada","Carson City"),
    ("New Hampshire","Concord"),("New Jersey","Trenton"),("New Mexico","Santa Fe"),("New York","Albany"),
    ("North Carolina","Raleigh"),("North Dakota","Bismarck"),("Ohio","Columbus"),("Oklahoma","Oklahoma City"),
    ("Oregon","Salem"),("Pennsylvania","Harrisburg"),("Rhode Island","Providence"),("South Carolina","Columbia"),
    ("South Dakota","Pierre"),("Tennessee","Nashville"),("Texas","Austin"),("Utah","Salt Lake City"),
    ("Vermont","Montpelier"),("Virginia","Richmond"),("Washington","Olympia"),("West Virginia","Charleston"),
    ("Wisconsin","Madison"),("Wyoming","Cheyenne"),
]
state_capitals = [{"state": s, "capital": c, "id": f"cap_{i+1:02d}"} for i,(s,c) in enumerate(capitals)]
with open(OUT / "state_capitals.json", "w") as f:
    json.dump(state_capitals, f, indent=2)
print(f"capitals: {len(state_capitals)}")

# --- 200 USA cities ---
usa_city_list = [
    ("New York","NY",8400000),("Los Angeles","CA",3900000),("Chicago","IL",2700000),("Houston","TX",2300000),
    ("Phoenix","AZ",1600000),("Philadelphia","PA",1600000),("San Antonio","TX",1500000),("San Diego","CA",1400000),
    ("Dallas","TX",1300000),("San Jose","CA",1000000),("Austin","TX",980000),("Jacksonville","FL",950000),
    ("Fort Worth","TX",920000),("Columbus","OH",900000),("Charlotte","NC",880000),("San Francisco","CA",870000),
    ("Indianapolis","IN",880000),("Seattle","WA",750000),("Denver","CO",720000),("Washington","DC",690000),
    ("Boston","MA",680000),("El Paso","TX",680000),("Nashville","TN",690000),("Detroit","MI",630000),
    ("Oklahoma City","OK",680000),("Portland","OR",650000),("Las Vegas","NV",650000),("Memphis","TN",630000),
    ("Louisville","KY",630000),("Baltimore","MD",580000),("Milwaukee","WI",570000),("Albuquerque","NM",560000),
    ("Tucson","AZ",550000),("Fresno","CA",540000),("Sacramento","CA",520000),("Mesa","AZ",510000),
    ("Kansas City","MO",500000),("Atlanta","GA",500000),("Omaha","NE",480000),("Colorado Springs","CO",480000),
    ("Raleigh","NC",470000),("Miami","FL",450000),("Long Beach","CA",460000),("Virginia Beach","VA",450000),
    ("Oakland","CA",430000),("Minneapolis","MN",430000),("Tulsa","OK",410000),("Tampa","FL",400000),
    ("Arlington","TX",400000),("New Orleans","LA",380000),("Wichita","KS",390000),("Cleveland","OH",370000),
    ("Bakersfield","CA",400000),("Aurora","CO",390000),("Anaheim","CA",350000),("Honolulu","HI",350000),
    ("Santa Ana","CA",310000),("Riverside","CA",320000),("Corpus Christi","TX",320000),("Lexington","KY",320000),
    ("Stockton","CA",320000),("Henderson","NV",320000),("Saint Paul","MN",310000),("St. Louis","MO",290000),
    ("Cincinnati","OH",310000),("Pittsburgh","PA",300000),("Greensboro","NC",300000),("Anchorage","AK",290000),
    ("Plano","TX",290000),("Lincoln","NE",290000),("Orlando","FL",310000),("Irvine","CA",310000),
    ("Newark","NJ",310000),("Durham","NC",290000),("Chula Vista","CA",280000),("Toledo","OH",270000),
    ("Fort Wayne","IN",270000),("St. Petersburg","FL",260000),("Laredo","TX",260000),("Jersey City","NJ",290000),
    ("Chandler","AZ",280000),("Madison","WI",270000),("Lubbock","TX",260000),("Scottsdale","AZ",250000),
    ("Reno","NV",260000),("Buffalo","NY",270000),("Gilbert","AZ",270000),("Glendale","AZ",250000),
    ("North Las Vegas","NV",270000),("Winston-Salem","NC",250000),("Chesapeake","VA",250000),("Norfolk","VA",240000),
    ("Fremont","CA",230000),("Garland","TX",240000),("Irving","TX",250000),("Hialeah","FL",220000),
    ("Richmond","VA",230000),("Boise","ID",240000),("Spokane","WA",230000),("Baton Rouge","LA",220000),
    ("Tacoma","WA",220000),("San Bernardino","CA",220000),("Modesto","CA",220000),("Fontana","CA",210000),
    ("Des Moines","IA",210000),("Moreno Valley","CA",210000),("Santa Clarita","CA",220000),("Fayetteville","NC",210000),
    ("Birmingham","AL",200000),("Oxnard","CA",200000),("Rochester","NY",210000),("Port St. Lucie","FL",220000),
    ("Grand Rapids","MI",200000),("Huntsville","AL",220000),("Salt Lake City","UT",200000),("Frisco","TX",220000),
    ("Yonkers","NY",210000),("Amarillo","TX",200000),("Huntington Beach","CA",200000),("McKinney","TX",210000),
    ("Montgomery","AL",200000),("Augusta","GA",200000),("Aurora","IL",180000),("Akron","OH",190000),
    ("Little Rock","AR",200000),("Tempe","AZ",190000),("Columbus","GA",190000),("Overland Park","KS",200000),
    ("Grand Prairie","TX",200000),("Tallahassee","FL",200000),("Cape Coral","FL",200000),("Mobile","AL",180000),
    ("Knoxville","TN",190000),("Shreveport","LA",180000),("Worcester","MA",200000),("Ontario","CA",180000),
    ("Vancouver","WA",190000),("Sioux Falls","SD",200000),("Chattanooga","TN",180000),("Brownsville","TX",190000),
    ("Fort Lauderdale","FL",180000),("Providence","RI",190000),("Newport News","VA",180000),("Rancho Cucamonga","CA",180000),
    ("Santa Rosa","CA",180000),("Peoria","AZ",190000),("Oceanside","CA",170000),("Elk Grove","CA",180000),
    ("Salem","OR",180000),("Pembroke Pines","FL",170000),("Eugene","OR",170000),("Garden Grove","CA",170000),
    ("Cary","NC",180000),("Fort Collins","CO",170000),("Corona","CA",160000),("Springfield","MO",170000),
    ("Jackson","MS",150000),("Alexandria","VA",160000),("Hayward","CA",160000),("Clarksville","TN",170000),
    ("Lakewood","CO",160000),("Lancaster","CA",160000),("Salinas","CA",160000),("Palmdale","CA",160000),
    ("Hollywood","FL",150000),("Springfield","MA",150000),("Macon","GA",150000),("Kansas City","KS",150000),
    ("Sunnyvale","CA",155000),("Pomona","CA",150000),("Escondido","CA",150000),("Pasadena","TX",150000),
    ("Rockford","IL",145000),("Joliet","IL",150000),("Paterson","NJ",160000),("Torrance","CA",145000),
    ("Bridgeport","CT",145000),("Naperville","IL",150000),("Syracuse","NY",145000),("Savannah","GA",145000),
    ("Mesquite","TX",150000),("Dayton","OH",140000),("Pasadena","CA",140000),("Orange","CA",140000),
    ("Fullerton","CA",140000),("Killeen","TX",155000),("Bellevue","WA",150000),("Warren","MI",135000),
    ("West Valley City","UT",140000),("Columbia","SC",140000),("Olathe","KS",145000),("Sterling Heights","MI",135000),
    ("New Haven","CT",135000),("Miramar","FL",140000),("Waco","TX",140000),("Thousand Oaks","CA",130000),
    ("Cedar Rapids","IA",135000),("Charleston","SC",150000),("Visalia","CA",140000),("Topeka","KS",125000),
    ("Elizabeth","NJ",135000),("Gainesville","FL",140000),("Thornton","CO",145000),("Roseville","CA",150000),
    ("Carrollton","TX",145000),("Coral Springs","FL",135000),("Stamford","CT",135000),("Simi Valley","CA",125000),
    ("Concord","CA",125000),("Hartford","CT",120000),("Kent","WA",135000),("Lafayette","LA",125000),
    ("Midland","TX",135000),("Surprise","AZ",145000),("Denton","TX",150000),("Victorville","CA",135000),
]
# Ensure 200
while len(usa_city_list) < 200:
    usa_city_list.append((f"City{len(usa_city_list)}", "XX", 50000))
usa_cities = [{"id": f"usa_{i+1:03d}", "name": n, "state": s, "population": p} for i,(n,s,p) in enumerate(usa_city_list[:200])]
with open(OUT / "usa_cities.json", "w") as f:
    json.dump(usa_cities, f, indent=2)
print(f"usa_cities: {len(usa_cities)}")

# --- World cities with facts (100) ---
world = [
    ("Tokyo","Japan","The largest metro area in the world and home to over 37 million people."),
    ("Delhi","India","One of the oldest cities in the world, with history spanning thousands of years."),
    ("Shanghai","China","China's biggest city and a global financial center on the Huangpu River."),
    ("São Paulo","Brazil","The largest city in the Southern Hemisphere."),
    ("Mexico City","Mexico","Built on the ruins of the Aztec capital Tenochtitlan."),
    ("Cairo","Egypt","Near the ancient Pyramids of Giza, one of the Seven Wonders."),
    ("Mumbai","India","Home of Bollywood and India's financial capital."),
    ("Beijing","China","Capital of China and home to the Forbidden City."),
    ("Dhaka","Bangladesh","One of the most densely populated cities on Earth."),
    ("Osaka","Japan","Famous for street food, especially takoyaki and okonomiyaki."),
    ("New York","USA","Nicknamed the Big Apple and home to the Statue of Liberty."),
    ("Karachi","Pakistan","Pakistan's largest city and main seaport."),
    ("Buenos Aires","Argentina","Known for tango dancing and colorful La Boca neighborhood."),
    ("Chongqing","China","A huge inland megacity at the confluence of two rivers."),
    ("Istanbul","Turkey","The only major city that sits on two continents: Europe and Asia."),
    ("Kolkata","India","Known as the City of Joy and famous for its literature and arts."),
    ("Manila","Philippines","Capital region of the Philippines with a historic walled city, Intramuros."),
    ("Lagos","Nigeria","Africa's largest city and a major economic hub."),
    ("Rio de Janeiro","Brazil","Famous for Carnival, Christ the Redeemer, and Copacabana Beach."),
    ("Tianjin","China","A major port city near Beijing."),
    ("Kinshasa","DR Congo","Capital of the Democratic Republic of the Congo on the Congo River."),
    ("Guangzhou","China","A historic trading port on the Pearl River."),
    ("Los Angeles","USA","Entertainment capital known for Hollywood."),
    ("Moscow","Russia","Home to the colorful onion domes of Saint Basil's Cathedral."),
    ("Shenzhen","China","Grew from a fishing village into a tech megacity in decades."),
    ("Lahore","Pakistan","Known as the City of Gardens with beautiful Mughal architecture."),
    ("Bangalore","India","India's Silicon Valley and tech hub."),
    ("Paris","France","The City of Light, home to the Eiffel Tower and Louvre."),
    ("Bogotá","Colombia","High-altitude capital in the Andes mountains."),
    ("Jakarta","Indonesia","Capital of Indonesia on the island of Java."),
    ("Chennai","India","A major South Indian port known for temples and classical music."),
    ("Lima","Peru","Capital of Peru near the Pacific coast."),
    ("Bangkok","Thailand","Famous for ornate temples and floating markets."),
    ("Seoul","South Korea","A high-tech capital with ancient palaces and K-pop culture."),
    ("Nagoya","Japan","An industrial hub and home to Toyota's origins."),
    ("Hyderabad","India","Known as the City of Pearls and a growing tech center."),
    ("London","UK","Home to Big Ben, the Thames, and centuries of royal history."),
    ("Tehran","Iran","Capital of Iran at the foot of the Alborz mountains."),
    ("Chicago","USA","Nicknamed the Windy City with iconic skyscrapers."),
    ("Chengdu","China","Famous for giant pandas and spicy Sichuan cuisine."),
    ("Nanjing","China","A historic capital with beautiful city walls."),
    ("Wuhan","China","Where the Yangtze and Han rivers meet."),
    ("Ho Chi Minh City","Vietnam","Vietnam's largest city, once called Saigon."),
    ("Luanda","Angola","Capital of Angola on the Atlantic coast."),
    ("Ahmedabad","India","Known for Gandhi's ashram and vibrant textiles."),
    ("Kuala Lumpur","Malaysia","Famous for the Petronas Twin Towers."),
    ("Xi'an","China","Start of the Silk Road and home of the Terracotta Army."),
    ("Hong Kong","China","A dense harbor city known for its skyline and dim sum."),
    ("Dongguan","China","A major manufacturing city in southern China."),
    ("Hangzhou","China","Famous for West Lake and tea culture."),
    ("Foshan","China","Known for martial arts history and ceramics."),
    ("Shenyang","China","An industrial center in northeastern China."),
    ("Riyadh","Saudi Arabia","Capital of Saudi Arabia in the desert."),
    ("Baghdad","Iraq","An ancient city on the Tigris River."),
    ("Santiago","Chile","Capital of Chile nestled between mountains and ocean."),
    ("Surat","India","A diamond and textile trading hub."),
    ("Madrid","Spain","Capital of Spain famous for art museums like the Prado."),
    ("Suzhou","China","Called the Venice of the East for its canals and gardens."),
    ("Pune","India","An education and tech hub in western India."),
    ("Harbin","China","Famous for its spectacular ice festival in winter."),
    ("Houston","USA","Space City — home of NASA's Johnson Space Center."),
    ("Dallas","USA","A major business center in Texas."),
    ("Toronto","Canada","Canada's largest city and a very multicultural hub."),
    ("Miami","USA","A sunny coastal city known for beaches and Cuban culture."),
    ("Singapore","Singapore","A city-state famous for gardens, cleanliness, and innovation."),
    ("Philadelphia","USA","Where the Declaration of Independence was signed."),
    ("Atlanta","USA","A major southern hub and birthplace of Martin Luther King Jr."),
    ("Fukuoka","Japan","A friendly port city on Japan's Kyushu island."),
    ("Khartoum","Sudan","Located where the Blue Nile and White Nile meet."),
    ("Barcelona","Spain","Famous for Gaudí architecture and Mediterranean beaches."),
    ("Johannesburg","South Africa","South Africa's largest city and an economic powerhouse."),
    ("Qingdao","China","A coastal city known for beaches and beer."),
    ("Dalian","China","A beautiful port city in northeastern China."),
    ("Washington","USA","Capital of the United States with many monuments."),
    ("Yangon","Myanmar","Former capital known for the golden Shwedagon Pagoda."),
    ("Alexandria","Egypt","Founded by Alexander the Great on the Mediterranean."),
    ("Jinan","China","Known as the City of Springs."),
    ("Guadalajara","Mexico","A cultural capital famous for mariachi music."),
    ("Melbourne","Australia","Often ranked among the world's most livable cities."),
    ("Berlin","Germany","Capital of Germany with a rich and complex history."),
    ("Sydney","Australia","Famous for its Opera House and Harbour Bridge."),
    ("Monterrey","Mexico","An industrial hub in northern Mexico."),
    ("Nairobi","Kenya","Capital of Kenya near national parks with wild animals."),
    ("Cape Town","South Africa","Beneath Table Mountain with stunning ocean views."),
    ("Ankara","Turkey","The capital of Turkey (not Istanbul!)."),
    ("Belém","Brazil","Gateway to the Amazon River."),
    ("Rome","Italy","The Eternal City with the Colosseum and ancient ruins."),
    ("Hanoi","Vietnam","Capital of Vietnam with a historic old quarter."),
    ("Addis Ababa","Ethiopia","Capital of Ethiopia and HQ of the African Union."),
    ("Medellín","Colombia","Once industrial, now known for innovation and cable cars."),
    ("Brasília","Brazil","A planned capital city designed in the shape of an airplane."),
    ("Dubai","UAE","Home to the Burj Khalifa, the world's tallest building."),
    ("Tashkent","Uzbekistan","Capital of Uzbekistan on the ancient Silk Road."),
    ("Jaipur","India","The Pink City famous for forts and palaces."),
    ("Recife","Brazil","A coastal city called the Venice of Brazil."),
    ("Changsha","China","Known for spicy Hunan cuisine."),
    ("Rawalpindi","Pakistan","A twin city to the capital Islamabad."),
    ("Hefei","China","A growing science and education center."),
    ("Kochi","India","A historic spice port on India's southwest coast."),
    ("Accra","Ghana","Capital of Ghana on the Atlantic Ocean."),
]
world_cities = [{"id": f"world_{i+1:03d}", "name": n, "country": c, "fact": f} for i,(n,c,f) in enumerate(world[:100])]
with open(OUT / "world_cities.json", "w") as f:
    json.dump(world_cities, f, indent=2)
print(f"world_cities: {len(world_cities)}")

# --- Travel / visited cities ---
travel = [
    {"id":"trav_01","name":"New York","country":"USA","nickname":"The Big Apple",
     "funFact":"Times Square gets its name from the New York Times newspaper building.",
     "landmarks":["Statue of Liberty","Central Park","Empire State Building","Brooklyn Bridge"],
     "food":["Pizza","Bagels","Cheesecake"],"tip":"Walk the High Line for great city views!"},
    {"id":"trav_02","name":"Los Angeles","country":"USA","nickname":"City of Angels",
     "funFact":"Hollywood was once a quiet farming town before movies arrived.",
     "landmarks":["Hollywood Sign","Santa Monica Pier","Griffith Observatory"],
     "food":["Tacos","Smoothies","In-N-Out"],"tip":"Watch a sunset at the beach!"},
    {"id":"trav_03","name":"Chicago","country":"USA","nickname":"The Windy City",
     "funFact":"Chicago's nickname is more about politics than wind — but it is breezy!",
     "landmarks":["Millennium Park","Willis Tower","Navy Pier"],
     "food":["Deep-dish pizza","Hot dogs","Popcorn"],"tip":"Visit Cloud Gate (the Bean)!"},
    {"id":"trav_04","name":"San Francisco","country":"USA","nickname":"The Golden City",
     "funFact":"The Golden Gate Bridge is actually painted international orange.",
     "landmarks":["Golden Gate Bridge","Alcatraz","Cable Cars","Fisherman's Wharf"],
     "food":["Sourdough","Clam chowder","Fortune cookies"],"tip":"Ride a cable car up the hills!"},
    {"id":"trav_05","name":"Washington","country":"USA","nickname":"The Capital",
     "funFact":"Washington, D.C. was designed by French engineer Pierre L'Enfant.",
     "landmarks":["White House","Lincoln Memorial","Smithsonian","Capitol"],
     "food":["Half-smokes","Museums snacks"],"tip":"Many Smithsonian museums are free!"},
    {"id":"trav_06","name":"Boston","country":"USA","nickname":"Beantown",
     "funFact":"Boston Common is the oldest public park in America (1634).",
     "landmarks":["Freedom Trail","Fenway Park","Boston Harbor"],
     "food":["Clam chowder","Lobster rolls","Cannoli"],"tip":"Walk the Freedom Trail!"},
    {"id":"trav_07","name":"Miami","country":"USA","nickname":"Magic City",
     "funFact":"Miami is the only major US city founded by a woman (Julia Tuttle).",
     "landmarks":["South Beach","Art Dec District","Everglades nearby"],
     "food":["Cuban sandwiches","Key lime pie","Mangoes"],"tip":"Try pastelitos at a Cuban bakery!"},
    {"id":"trav_08","name":"Seattle","country":"USA","nickname":"Emerald City",
     "funFact":"The Space Needle was built for the 1962 World's Fair.",
     "landmarks":["Space Needle","Pike Place Market","Ferry boats"],
     "food":["Coffee","Salmon","Cherries"],"tip":"Watch fish flying at Pike Place!"},
    {"id":"trav_09","name":"Paris","country":"France","nickname":"City of Light",
     "funFact":"There are more than 30 bridges over the Seine River in Paris.",
     "landmarks":["Eiffel Tower","Louvre","Notre-Dame","Arc de Triomphe"],
     "food":["Croissants","Macarons","Crepes"],"tip":"Climb the Eiffel Tower for sunset!"},
    {"id":"trav_10","name":"London","country":"UK","nickname":"The Big Smoke",
     "funFact":"Big Ben is actually the name of the bell, not the clock tower.",
     "landmarks":["Big Ben","Tower Bridge","Buckingham Palace","British Museum"],
     "food":["Fish and chips","Afternoon tea","Scones"],"tip":"Watch the Changing of the Guard!"},
    {"id":"trav_11","name":"Rome","country":"Italy","nickname":"The Eternal City",
     "funFact":"Romans threw coins in the Trevi Fountain for good luck — millions of euros a year!",
     "landmarks":["Colosseum","Trevi Fountain","Vatican","Pantheon"],
     "food":["Pasta","Gelato","Pizza"],"tip":"Toss a coin in the Trevi Fountain!"},
    {"id":"trav_12","name":"Barcelona","country":"Spain","nickname":"Ciutat Comtal",
     "funFact":"Gaudí's Sagrada Família has been under construction for over 140 years.",
     "landmarks":["Sagrada Família","Park Güell","Las Ramblas","Beach"],
     "food":["Paella","Tapas","Churros"],"tip":"Explore whimsical Park Güell!"},
    {"id":"trav_13","name":"Amsterdam","country":"Netherlands","nickname":"Venice of the North",
     "funFact":"Amsterdam has more bicycles than people!",
     "landmarks":["Canals","Anne Frank House","Van Gogh Museum","Rijksmuseum"],
     "food":["Stroopwafels","Pancakes","Cheese"],"tip":"Rent a bike and ride by the canals!"},
    {"id":"trav_14","name":"Berlin","country":"Germany","nickname":"Grey City with a Green Heart",
     "funFact":"Berlin has more bridges than Venice — over 1,700!",
     "landmarks":["Brandenburg Gate","Berlin Wall remnants","Museum Island"],
     "food":["Currywurst","Pretzels","Doner"],"tip":"See pieces of the Berlin Wall!"},
    {"id":"trav_15","name":"Vienna","country":"Austria","nickname":"City of Music",
     "funFact":"Mozart, Beethoven, and Strauss all lived and worked in Vienna.",
     "landmarks":["Schönbrunn Palace","St. Stephen's Cathedral","Prater Ferris Wheel"],
     "food":["Schnitzel","Sachertorte","Apple strudel"],"tip":"Try a famous Viennese café!"},
    {"id":"trav_16","name":"Prague","country":"Czech Republic","nickname":"City of a Hundred Spires",
     "funFact":"The Prague Astronomical Clock is over 600 years old.",
     "landmarks":["Charles Bridge","Prague Castle","Old Town Square"],
     "food":["Trdelník","Dumplings","Hot chocolate"],"tip":"Walk across Charles Bridge at dawn!"},
    {"id":"trav_17","name":"Florence","country":"Italy","nickname":"Cradle of the Renaissance",
     "funFact":"Michelangelo's David statue was carved from a single block of marble.",
     "landmarks":["Duomo","Uffizi Gallery","Ponte Vecchio","David"],
     "food":["Gelato","Pasta","Florentine steak"],"tip":"Climb the Duomo for rooftop views!"},
    {"id":"trav_18","name":"Venice","country":"Italy","nickname":"La Serenissima",
     "funFact":"Venice has no cars — people get around by boat and on foot.",
     "landmarks":["St. Mark's Square","Grand Canal","Rialto Bridge","Gondolas"],
     "food":["Seafood","Gelato","Cicchetti"],"tip":"Get lost in the winding alleyways!"},
    {"id":"trav_19","name":"Dublin","country":"Ireland","nickname":"Fair City",
     "funFact":"Dublin means 'black pool' in Irish (Dubh Linn).",
     "landmarks":["Trinity College","Temple Bar","St. Patrick's Cathedral","Ha'penny Bridge"],
     "food":["Irish stew","Soda bread","Fish and chips"],"tip":"See the Book of Kells at Trinity!"},
    {"id":"trav_20","name":"Edinburgh","country":"UK","nickname":"Auld Reekie",
     "funFact":"Edinburgh Castle sits on an extinct volcano called Castle Rock.",
     "landmarks":["Edinburgh Castle","Royal Mile","Arthur's Seat","Holyrood"],
     "food":["Shortbread","Haggis (optional!)","Irn-Bru"],"tip":"Hike Arthur's Seat for epic views!"},
]
with open(OUT / "travel_cities.json", "w") as f:
    json.dump(travel, f, indent=2)
print(f"travel: {len(travel)}")

# --- Level definitions (50+) ---
# Types: MATH, CAPITAL, USA_CITY, WORLD_FACT, TRAVEL, LOGO, GEOMETRY, MATCH, JIGSAW, TICTACTOE_AI, TICTACTOE_2P
levels = []
level_id = 1

def add(title, type_, difficulty, payload=None):
    global level_id
    levels.append({
        "id": level_id,
        "title": title,
        "type": type_,
        "difficulty": difficulty,
        "points": 10 + difficulty * 5,
        "payload": payload or {}
    })
    level_id += 1

# Intro math
for d in range(1, 6):
    add(f"Math Warm-Up {d}", "MATH", d, {"topic": "mixed", "count": 3})
# Capitals intro
for d in range(1, 5):
    add(f"Capital Quest {d}", "CAPITAL", d, {"count": 3})
# Logos
for d in range(1, 6):
    add(f"Logo Detective {d}", "LOGO", d, {"count": 4})
# USA cities
for d in range(1, 4):
    add(f"USA City Scout {d}", "USA_CITY", d, {"count": 3})
# Match
for d in range(1, 4):
    add(f"Match Magic {d}", "MATCH", d, {"pairs": 4 + d})
# Geometry
for d in range(1, 4):
    add(f"Shape Explorer {d}", "GEOMETRY", d, {"count": 3})
# Travel
for d in range(1, 5):
    add(f"Travel Memories {d}", "TRAVEL", d, {"count": 2})
# World facts
for d in range(1, 4):
    add(f"World Wanderer {d}", "WORLD_FACT", d, {"count": 3})
# Jigsaw
for d in range(1, 4):
    add(f"Puzzle Pieces {d}", "JIGSAW", d, {"grid": 2 + d})  # 3x3, 4x4, 5x5 conceptually 2+d
# Tic tac toe
add("Tic-Tac-Toe Challenge", "TICTACTOE_AI", 2, {})
add("Tic-Tac-Toe Duo", "TICTACTOE_2P", 1, {})
# More math topics
for topic, label in [("fractions","Fraction Fun"),("decimals","Decimal Dash"),
                     ("percentages","Percent Power"),("ratios","Ratio Rally"),
                     ("area","Area Ace"),("perimeter","Perimeter Pro"),
                     ("order","Order of Ops"),("word","Word Problems")]:
    for d in range(1, 3):
        add(f"{label} {d}", "MATH", d+1, {"topic": topic, "count": 3})
# More logos & capitals
for d in range(1, 4):
    add(f"Brand Brain {d}", "LOGO", d+2, {"count": 5})
for d in range(1, 3):
    add(f"State Master {d}", "CAPITAL", d+2, {"count": 4})
# Final challenges
add("Grand Logo Quiz", "LOGO", 4, {"count": 6})
add("Geography Finale", "CAPITAL", 4, {"count": 5})
add("Math Marathon", "MATH", 5, {"topic": "mixed", "count": 5})
add("World Champion", "WORLD_FACT", 4, {"count": 4})
add("Travel Trophy", "TRAVEL", 3, {"count": 3})
add("Ultimate Match", "MATCH", 4, {"pairs": 8})
add("Mega Puzzle", "JIGSAW", 4, {"grid": 4})
add("Shape Showdown", "GEOMETRY", 4, {"count": 4})
add("Final Tic-Tac-Toe", "TICTACTOE_AI", 3, {})
add("Spark Quest Finale", "MATH", 5, {"topic": "mixed", "count": 5})

with open(OUT / "levels.json", "w") as f:
    json.dump(levels, f, indent=2)
print(f"levels: {len(levels)}")
print("DONE")
