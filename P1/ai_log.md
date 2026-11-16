### Sun Break
AI would be good at writing the code that reads Open-Meteo's cloud data and find the nearest park from the lad & long, sending the scheduled alerts but probably not that good at deciding what actually counts as the "sun break" or how much cloud cover is clear enough
### Group restaurant
AI would be good at building the voting page and checking the votes that comes, but it would not be good at handling some messy social aspect like for example what happens when there's a tie, or when someone is vegetarian
### 3rd one
AI would be good at connecting the Open Food Facts and MealDB API, but bad at matching product names to recipe ingredients exactly, and also match how much the user has in the fridge with the one needed for the recipe
# MY AI LOG
## AI Log


Concept 2: Group Restaurant Picker
Concept 3: Fridge food and recipe matcher
I'm doing a project combining 2 APIs into a useful webapp. These are the 2 we think of, give me something thats specific for the other option.




Since both of yours are about **food**, your third concept should be about something completely different, so the three feel distinct. Here's one filled in using your template, plus two backups.


## Concept 1: Upacara Smoke Alert


**What is it:**
A service that checks the haze forecast every Sunday night for a school's exact location, and tells the principal whether Monday's outdoor flag ceremony is safe to hold outside.


**A sketch of the key moment:**
A WhatsApp-style message or email the principal gets on Sunday at 8 p.m.:
> ⚠️ **SMA Negeri 1 Pekanbaru, Monday 7:00 a.m.**
> Air quality: **Unhealthy** (PM2.5 forecast: 160)
> Fire hotspots within 50 km: **23** (up from 9 last week)
> Suggestion: hold the ceremony indoors or shorten it.
> [See the map]


*Draw this as a phone screen with the message.* That's your sketch.


**Who is it for:**
Principals and teachers at schools in haze-affected provinces (like Riau and Central Kalimantan), who decide each week whether students stand outside for 30–60 minutes during the Monday ceremony.


**What value it adds:**
Schools usually wait for official announcements, which can come late or be unreliable. This gives an **independent forecast the night before**, for their exact school, combining smoke levels with how many fires are nearby. Neither source does that alone.


**Which data it uses:**
- **Open-Meteo Air Quality:** hourly PM2.5 forecast for Monday morning at the school's location (no key)
- **NASA FIRMS:** satellite fire hotspots near the school (free key)


**Which depth item:**
**Acts over time.** A scheduled task runs every Sunday night and sends the alert without anyone opening the app.


**Saved data (JSON):** each school's name, location, contact, and alert level.


**User flow + states:**
1. **Sign up:** a teacher enters the school name, picks its location, and chooses an alert level ("warn me if Unhealthy or worse").
2. **Every Sunday 8 p.m.:** the app checks both APIs for that location.
3. **The message arrives:** safe ✅, caution ⚠️, or unhealthy 🚫, with a link to a map.
4. **Map page:** shows the school and nearby fire hotspots.


| State | What happens |
|---|---|
| **Empty** | No hotspots nearby and clean air → "Air looks good for Monday. No fires within 50 km." |
| **Error** | An API doesn't answer → the alert still sends, saying "Fire data unavailable tonight. Air quality only." If both fail: "We couldn't check tonight. Please check official reports." |
| **Loading** | On the map page: "Checking tonight's forecast..." while the APIs load |


**AI note (one sentence):**
AI would be good at writing the scheduled-task code and the map, but bad at knowing what PM2.5 level is actually dangerous for children or how Indonesian schools make these decisions, so we'd check that with real teachers.


---


Let's not do anything related with smoke, or it doesn't even have to be related with my previous API that I use. The quad bloom is really good, but since it detects quad cherry blossoms, it's only once a year. give me ideas


Here are year-round ideas: no food, no smoke, specific groups.


## 1. Sun Break Alert (Seattle winters)
- **The moment:** a phone notification at 1:40 p.m.: *"☀️ Sun break from 2:00 to 3:15 today, the first in 6 days. Nearest park: Cowen Park, 8 min walk."*
- **For:** UW students who go days without sunlight in Seattle's gray winter, and want to catch the rare sunny hour.
- **Value:** weather apps say "mostly cloudy" all day; this finds the **specific clear hour** and tells you where to go, right when it matters.
- **APIs:** Open-Meteo (hourly cloud cover and sunshine, no key) + Seattle Open Data parks (no key)
- **Depth:** **Acts over time** (checks every morning, alerts before a sun break)
- **Saved data:** each user's neighborhood and preferred alert time


## 2. Golden Hour Spots (sunset photos)
- **The moment:** *"Tonight's sunset at 4:28 p.m. Clouds: low on the horizon, high above, so a colorful sky is likely. Best spot near you: Gas Works Park."*
- **For:** student photographers, and anyone taking graduation or couple photos around campus.
- **Value:** sunset apps give the time, weather apps give clouds; together they predict whether the sunset will actually be **pretty** and where to watch it.
- **APIs:** Sunrise-Sunset API (no key) + Open-Meteo cloud layers (no key)
- **Depth:** **Made for a place** (a map of photo spots)
- **Saved data:** spots users add, with their photos' ratings


## 3. What's Blooming at the Arboretum (the year-round Quad idea)
- **The moment:** a map of the Washington Park Arboretum: *"This week: witch hazel and camellias blooming (12 sightings). Best path: Azalea Way."*
- **For:** UW students and visitors who walk the Arboretum or Botanic Gardens. Something blooms almost every month, not just cherries.
- **Value:** people walk around without knowing what's in season or where; this uses real recent sightings.
- **APIs:** iNaturalist (recent flowering sightings near the Arboretum, no key) + Open-Meteo (this week's weather, no key)
- **Depth:** **Made for a place**
- **Saved data:** a user's "seen it" list, or their favorite plants


## 4. Campus Bird ID
- **The moment:** *"Birds seen near the Quad this month: Steller's jay, Anna's hummingbird, bald eagle. Tap to hear each one's call."*
- **For:** students who hear birds on campus and want to know what they are.
- **APIs:** iNaturalist (bird sightings around UW, no key) + Wikipedia (photos and short summaries, no key)
- **Depth:** **Many lenses** (sightings + description + map in one place)
- **Saved data:** each student's "birds I've spotted" checklist


## 5. Husky Stadium Station Board
- **The moment:** a screen at the station: *"Next Link train north: 3 min. Bus 44 to Ballard: 7 min. Rain starts in 20 min, so bring an umbrella."*
- **For:** UW students rushing from class to the light rail or bus.
- **APIs:** OneBusAway Puget Sound (free key) + Open-Meteo (no key)
- **Depth:** **Made for a place** (a page built to run on a display)
- **Saved data:** favorite stops


---


**My pick for your third concept: #1, Sun Break Alert.** It's year-round (most useful in winter, when it's needed most), very Seattle-specific, has a clear key moment for the sketch, and uses **Acts over time**. That's a different depth item from a Multiplayer restaurant picker and an AI-based fridge matcher, so your three concepts will feel clearly distinct.


Test the APIs first by pasting a URL in your browser. Then tell me which one you choose, and I'll fill it into your template like before.


Can you help me find APIs that is gonna be used and what data does it hold? Because how can they suggest guesswork parks if the API isn't for like location?


Good catch, you're right. Neither API knows anything about photo spots. Here's exactly what each one holds:


**1. Sunrise-Sunset API** (sunrise-sunset.org, no key)
You give it a **latitude and longitude** and a date. It gives back **times**:
- sunrise and sunset
- golden hour times (in some versions), plus civil twilight, the soft light after sunset
It has **no** weather and **no** places.


**2. Open-Meteo** (no key)
You give it a latitude and longitude. It gives back the **weather by hour**, including cloud cover split into layers:
- `cloud_cover_low`, `cloud_cover_mid`, `cloud_cover_high` (percent)
This is the clever part: **high, thin clouds with a clear horizon** usually make a colorful sunset, while **thick low clouds** block it. So the app can guess "good sunset tonight" or "skip it."


**So where do the spots come from?** That was a gap in my description. Two options:


- **Your own saved data (simplest):** you and your partner make a small JSON list of spots, like Gas Works Park, Kerry Park, and the UW Drumheller Fountain, with their coordinates and which way they face. Users can **add their own spots** and rate how the sunset looked there. This also covers the project's **"saved data"** requirement.
- **A third source:** Seattle's open data portal (data.seattle.gov) has **park datasets with names and locations**, which could give you a list of parks automatically. (Check the exact dataset there before relying on it.)


Then the app works like this:
> **Sunrise-Sunset:** *when* to go → **Open-Meteo:** *whether* it's worth going → **your spot list:** *where* to go


That's also a good point for your **"data source fit"** row: you're being honest that the APIs give the time and the clouds, and your own saved data gives the places.


No! Based on the P1 project brief you shared, you only need to develop one project idea, not three.

I suggested brainstorming 2–3 ideas because it's helpful when discussing options with your partner, but it's not a requirement in the brief.

For your Rain-Friendly Commute Planner, you could propose:
- Target users: UW students who commute by public transportation.
- Problem: Students don't always know when to leave home to avoid rain or missing their bus.
- Two APIs: OneBusAway API + a weather API.
- Main feature: Recommend when to leave based on bus arrival times and rain forecasts.
- Saved data: Favorite bus stops, routes, or commute preferences.
- Depth item: Many lenses or Made for a place.
- Testing: Have at least three UW students try the app.
I actually think this is a promising idea because it combines two types of information to help users make a decision, rather than just displaying weather and bus schedules separately.

One thing to clarify: The brief you shared doesn't include the specific P1 submission instructions or rubric. It describes the requirements for the overall P1–P3 project. If you send me the P1 submission instructions, I can tell you exactly what you need to turn in.

can we have some other type of idea? i need 3 total but i wamt a lot of idea and pick 3

Yes!! Since you need to narrow it down to **3 project ideas**, I think we should brainstorm a lot of different types first, not just transportation!

For HCDE 310, I would look for ideas that are **creative, useful for real people, possible to build with Python + Flask, and interesting from a UX perspective.**

I'll give you 20 ideas across different categories. Each one has potential for two APIs/datasets, saved data, and at least one depth item.

## **1. Transportation & everyday life**

[KUOW - ‘#WeekWithoutDriving’ Day 1: Waiting for the bus in the rain](https://images.openai.com/static-rsc-4/D4_uV-c5TNX9He-zMvTjZjfZZ9w8MO33DBt947-YwQ3aGLF1QkLfobfVlc30_b_5Ew5dv4jGY_B755wCBGpmSLSrsVk2VoiO9ktUMsFlLWwzK6c9gZ4vs2HnglGGiLJq6bl_AR6g3gK7WE5X-83gyQ8JBzIdPv2x4vGw_VrOau0?purpose=inline)

**1. Rain-Friendly Commute Planner**&#x20;

Strong candidate



Helps UW students decide when to leave based on bus arrivals and rain forecasts.

Sources: OneBusAway + Open-Meteo.

Depth: Many lenses / Made for a place.

[Endgültig nicht bestanden: Optionen & Neustart 2026 | Spickprofi](https://images.openai.com/static-rsc-4/1DjBNWXtuEanPJWG1T3VSEi0RBmPglmGSBrUOxn3QzDGEMyGp57Fh_9ih0AX85kE1ZGxMwr69KXBtCPRCNtE0Uq5rm38SeoWGtsRw_eU6ypXc7UQ3YkL61mh0tKclgyePyTagJh2xvhuL1K-NDzI2OzGPPrnOmRWOEIoYW9uq_w?purpose=inline)

**2. Perfect Study Spot Finder**

Recommends campus study spots based on building hours, weather, and student preferences.

Sources: Campus location/hours dataset + weather API.

Depth: Made for a place.

[下関市立大学生協　食堂の営業時間 | 下関市立大学生協による在学生の学生生活応援サイト「maruco」](https://images.openai.com/static-rsc-4/qOL5YMZN2XjxIemBe-F4v-GfOSj1u70RF4s6zxO8M5gos5zMAvblGIg7USQozW14HFkesrLCcZRIbp7qjhoSXPs7jEhUW2QrFZ_kN0UMtMuzts4mdtC9sYA9p2DW9-F4bnNobXmJwMq0aOgBigU_lWQHbEP98sSD6nNIC3fYCNM?purpose=inline)

**3. Campus Food Decision Helper**

Suggests where to eat based on budget, dietary needs, and available dining options.

Sources: Campus dining menus + food nutrition dataset.

Depth: Many lenses.

[미국 시애틀 1월 날씨 가이드 – 겨울비와 짙은 구름, 촉촉한 퍼시픽 노스웨스트의 한겨울 분위기](https://images.openai.com/static-rsc-4/tuzanN88B7Zu1-j867O83xXhRg1yuuYVhuHcWNdmRS1ElNFpkeC5k0YTn5L8H5KkBp8PmHbPQ3hYAAXu4L_WfgRQfJiLJ5xHi7aEQXdj8R4MsuIEFg1MRgOEj2SxxhFdI1LQ2fOQVGKIEzVP0CSSvrcrvEpu9Sts9Sa6-QsvkUI?purpose=inline)

**4. Rainy-Day Activity Finder**

Suggests indoor activities or outdoor activities based on current weather and local events.

Sources: Weather API + local events dataset.

Depth: Many lenses.

## **2. Productivity & student life**

[Academic Planners  – CampusKit](https://images.openai.com/static-rsc-4/DMWXEJWY4xbqjrs95rrCImJH4vux2cjUhzPhbZheQ9NiO5p9vKjAVaiFa_oormadaQu-Z-urbhyvUkZim6-dNOBtcPNrqRgCywbyGoTQHw2ahlHaBLnwamfCUT8-2-y64h39r3aWaour5n65CcQNJCFt20Adg1rmRq7rTn_0pMU?purpose=inline)

**5. Smart Study Break Planner**

Recommends break activities based on study duration, weather, and nearby places.

Sources: Weather API + OpenStreetMap Overpass API.

Depth: Made for a place.

[Semester Plan Around Work, Classes, and Exams](https://images.openai.com/static-rsc-4/3GiizcoQjrW461a51lMD6Dpl8v8AtbYi7lVTMhspseULP3ewpayEqgJ_r4BiAjvwUK1YjVNRK8aDxSft3jt81O_reWWJ615m452iLTeTDt6bpNfLgpLyBr9vRa-AubstWrmUKX8MlrbWWWgGcm6cMAraWQpzF39f2qC0jyJKG1Q?purpose=inline)

**6. Campus Event Matchmaker**

Helps students discover campus events based on interests, location, and available time.

Sources: UW events calendar + weather API.

Depth: Many lenses.

[Ters Yüz Edilmiş Sınıf Modelinin Matematik Öğretiminde Kullanımı ve Etkileri | KÜRE Ansiklopedi](https://images.openai.com/static-rsc-4/ehrmVpWmvV308I5WB1xYRJg4FS0LOtYsXcN0zmAuGahoGbGdFwyYaELkcKMmI1-ywpTZ0umBg5vZFx1mR29EyrkeT2BcgcYo_i82UV_xRGIrsNRTXUMFXPYe6w7-pB4S_bx_epvH1ADpb96fY4iM6giEWJyZJ7glpobTD4miMLo?purpose=inline)

**7. Group Study Time Finder**

Helps classmates find overlapping availability and recommends meeting spots.

Sources: Campus study-location dataset + weather API.

Depth: Multiplayer.

[İTÜ ders programı nasıl yapılır? - Aradığınız cevap YaCevap’ta](https://images.openai.com/static-rsc-4/ewHX0spb8KBgsBOsu59chCbycPC3YKr3R3Y1No51sD0XRLBSDgnEC1AnWfyvcu4_rYtgYK0ehp9auoJrjk1fAPJ_XkL6-EToauJfCHX5qHNYbV8wwMYvJXGhpv8Fd5NFTf52VdlXleQnVBuhU2eu2npIQyJpX4G82X8D7Ut3MzU?purpose=inline)

**8. Assignment Workload Planner**

Helps students plan assignments based on deadlines, estimated workload, and available study time.

Sources: Course assignment export + academic calendar dataset.

Depth: Many lenses.

## **3. Health, wellness & accessibility**

[Best time of day to walk: Morning vs evening explained | Walks4all](https://images.openai.com/static-rsc-4/fnMkhaRUdgve0z2KjZ1H6fTVWXXghq4lnNpNCxxznrJf5YorbXhcebmMJUSlIsWdOJmjwnU4lDuYg28yunpIG5W8W-1qimiM639hBdSitvmPZ9RralldWwUtRtHTunxarSWvhPftDge8K4NI8hrr5bd6ZJ4XEyF4a4LyoyHUrDg?purpose=inline)

**9. Mood-Based Outdoor Activity Finder**

Suggests walks or relaxing outdoor activities based on how users feel and current conditions.

Sources: Weather API + parks/trails dataset.

Depth: Made for a place.

[ADA Compliance in Online Learning: What University Leaders Must Know — And How Babb Education Can Help - Babb Education](https://images.openai.com/static-rsc-4/5W1u9N-hx8rxB8aMjlksMcGmHDzXNE7gp2YBy9qiyqF-lI5hEx7MDRnTgneyyZ69ooDPOsclfgGoQ-iwWYhMbcM_Jxf1tSrUElNxf9kCQ7OTQvJ5NOXFqJNPW21v3M7tUNPhvRQmbl-tWO1grg7dVb9IPsCgBu-Q1YagTJpOP2c?purpose=inline)

**10. Accessible Campus Route Helper**

Helps students identify campus routes and buildings with accessibility information.

Sources: Campus accessibility data + OpenStreetMap.

Depth: Made for a place.

Requires reliable accessibility data; don't promise verified accessible routes without it.

[Best Migros Products for Swiss Family Budgets](https://images.openai.com/static-rsc-4/zmDU7plPtPJNa9SuB-V094UD9AcXf8N2CRAcd1ZLOt7NEbA-Zn3moKGOueKTTSsN8DtloW3M4PMaL0GsEJDOofiQPLmuFoN2wM7ZE2OA8yXFSeDhmDpoaNV6BcoYaNCpnAUhhf04jrfJs_yWU5mi4YSYs2kLWF_HOqYHK4HIQKE?purpose=inline)

**11. Budget-Friendly Healthy Meal Planner**

Suggests recipes based on ingredients, budget, and nutritional preferences.

Sources: TheMealDB + USDA FoodData Central.

Depth: Many lenses.

[Quanto conta il Noise Cancelling nell’ascolto per audiofili? - Tom's Hardware](https://images.openai.com/static-rsc-4/K30_Nb1kBqZrgqZ-GQ74rtp9ab_aMTAxnQdbBoB-6tRgJuvpmjRXhtcNaib5qRw5bryNCX4JLFqka4eC8x7uT_uWvYvQ-VTEk6z0bezBbIqUDwWFWD-hJ3qGkwPj8WbhjO1By24hmx3oEFka4mKp1jM63ezpVsEPf07FrhhYo9k?purpose=inline)

**12. Sensory-Friendly Space Finder**

Helps students who prefer quieter or lower-stimulation environments find suitable spaces.

Sources: Campus space dataset + OpenStreetMap.

Depth: Made for a place.

Would need user research or observations to establish sensory conditions.

## **4. Entertainment, hobbies & lifestyle**

[Kitap okumak mı, dizi-film izlemek mi? - KizlarSoruyor](https://images.openai.com/static-rsc-4/OFxMBx6Vg-_tueCHMWWbHNaOz6f23HCZNPB2E4t1Jx31g18rSi4XBjSW2RhE1u-6cGbnbxTyUNxYhs_weqXu7YMSGBx3yZdyloRdZYGs4v5GlKmoAM-19kvKq1RbLgfZYvi0kGU-EAgfKsogTA-kVisa6lAyCT2vTXNQbe_zw-w?purpose=inline)

**13. Movie Night Decision Maker**

Helps friends choose movies based on everyone's preferences, genres, and ratings.

Sources: TMDB + OMDb.

Depth: Multiplayer / Many lenses.

[Baking ingredients kitchen counter: eggs | Premium Photo  - rawpixel](https://images.openai.com/static-rsc-4/9zZCIY3BbT8p_zD-C1bRzWKthjccurR4DMO-uaqtSOam39IPSfoypxggAHk6CmQAabJfhDAI5Q1rvuyOSkIv--QGTqpG38dzSa4WzBVGzUFRPEpQvk2t5coev8L4zOgwSXEo30vvBEKtJMAjeM9BVn9Lnr3QJUqzLFfMVz9XGR8?purpose=inline)

**14. What Can I Bake?**

Suggests baking recipes based on ingredients already at home and dietary preferences.

Sources: TheMealDB + USDA FoodData Central.

Depth: Many lenses.

[Smiling black friends planning vacation, using map and laptop](https://images.openai.com/static-rsc-4/IQ3HAFF7qKnHM74aErs5t7rnDG3AVyNselEvjMUaHDm6wSmzI7wPEPaV-_c7lNibkre15u6aYjNQU-07_84sLL_5pDgDHsJY4GtlkdV8kU6pkZ7yrEk4eEj3ABqkzvLge18bZdpGRksY6eiTmQh_4z3_Tz78I-qJGhdBFtFqhybJ7oWEeTzRsK8KkRdBhh2f?purpose=inline)

**15. Group Trip Decision Helper**

Helps friends choose activities that fit everyone's budget, interests, and weather conditions.

Sources: OpenStreetMap + weather API.

Depth: Multiplayer / Many lenses.

[The Bookseller - Editor's Letter - How we manifest? It's all about the books](https://images.openai.com/static-rsc-4/Cyp77rWgP9SfDvuuOhp3uW2WVLYEvGwklX-EHALfCesj-9L-yArxeNnDwtV7LX1_5kC-5lNc3-H34_fNyaixO8bYLIqIop3jOyGI5vZ-hHNtLyUt4ROD1nDu9x8CgeRjDjiCnrSBWkXI7SZr-QAd0qEkC43xwGOWFltEmskBvZA?purpose=inline)

**16. Book Discovery & Reading Tracker**

Recommends books and lets users save reading lists and compare editions.

Sources: Open Library + Google Books.

Depth: Many lenses.

## **5. Community & sustainability**

[Free Store | Office of Sustainability](https://images.openai.com/static-rsc-4/4uxy6I1brAWPAynAi46q_Kq_onl1LQIgPfYUaB1lvrOiLPYO8CNEInyXs_icxHdETSuWU7kTlVscx7g8mmHdnKsaD--0IUDniibJbSLKZL6im1c4QLqoL17kwKo4mtP77Xg14jdHY-H9jKO-ZRvQYew6bbnMctSyL_lTTRzKRUA?purpose=inline)

**17. Where Should I Donate This?**

Helps students find appropriate donation locations based on the item, location, and accepted materials.

Sources: OpenStreetMap + local donation organization dataset.

Depth: Made for a place.

[Medium Simple Sort Triple Recycling & Trash Station | Recycle Away](https://images.openai.com/static-rsc-4/PiWJoTu_ke_Tj_vvLMNACOOyl5Jqpp50bZUE8ywv3L9B10HLuEH8zozwHkkYctwKCFsX6YeksLq-TtPAHADdmyhRzTsXEE-cQdiUbFiXUHXd-HPjevD78XoO8WDvadn36_SXXempgzeds3s3MFl9O8cUCrSjudbDLf6bBbQP7Zo?purpose=inline)

**18. Recycling Decision Helper**

Helps students identify where to dispose of common items using local disposal rules.

Sources: Seattle recycling rules dataset + product/material dataset.

Depth: Made for a place.

[Get Involved: Join R.O.C.K. Ministries today!](https://images.openai.com/static-rsc-4/W8wFcmhWoI8Ae34PupefzC1l0KAdd0hdUG57K9np8YH864qk7VFJOZkYE6_Pjb6vZYrPYC9YX_fI5e_ZkLkPAfyZM2JYzotYROXzNytZplW4s83RD-B4JLQDfcvCjk86wI0AA-SZp4dqHWw0CoByWE2XEPZGNJAgVIhT_haOqtc?purpose=inline)

**19. Volunteer Opportunity Matchmaker**

Helps students discover volunteering opportunities based on interests, schedule, and transportation.

Sources: Volunteer opportunity dataset + transit API.

Depth: Many lenses.

[Local Farms in Manitoba | FindaFarmer](https://images.openai.com/static-rsc-4/aBS1ncVjugVRuBPRvJV1eRq7uVTo1mrKKYvJ-3Lm0ul_jL57Y5cW75s2NcP1dLOmECwaxTYLpNOE3eDctZL97ZQ0obowp7TVkSuyEeK0ZmTkpG6vsQbFobwm2c-IbWHEpWdgo0h5Dey9ouqWiDRFyPA41x7DPBjEW__la_oZJGo?purpose=inline)

**20. Seasonal Local Food Finder**

Helps students discover seasonal ingredients, nearby markets, and recipes.

Sources: Seasonal produce dataset + OpenStreetMap.

Depth: Many lenses.

## **My top 5 for your project**

These are the ones I'd prioritize for a two-person team learning Flask and API integration.

| Idea                          | Difficulty estimate | Why I'd consider it                                   |
| ----------------------------- | ------------------- | ----------------------------------------------------- |
| Rain-Friendly Commute Planner | Medium              | Clear everyday problem and useful combination of data |
| Movie Night Decision Maker    | Easy–Medium         | Fun to test, strong multiplayer potential             |
| What Can I Bake?              | Easy–Medium         | Manageable features and a specific target audience    |
| Campus Event Matchmaker       | Medium              | Strong relevance to UW students                       |
| Budget-Friendly Meal Planner  | Medium              | Good opportunity for personalization and saved data   |

*Difficulty estimates assume a small MVP. API access, data quality, and deployment still need to be checked.*

## **Pick your favorite ideas**

Choose as many as you want. We can then compare them and narrow them down to your final three.

**Idea shortlist**

1 selected

Rain-Friendly Commute Planner

Perfect Study Spot Finder

Campus Food Decision Helper

Rainy-Day Activity Finder

Smart Study Break Planner

Campus Event Matchmaker

Group Study Time Finder

Assignment Workload Planner

Mood-Based Outdoor Activity Finder

Accessible Campus Route Helper

Budget-Friendly Healthy Meal Planner

Sensory-Friendly Space Finder

Movie Night Decision Maker

What Can I Bake?

Group Trip Decision Helper

Book Discovery & Reading Tracker

Where Should I Donate This?

Recycling Decision Helper

Volunteer Opportunity Matchmaker

Seasonal Local Food Finder

Compare my selected ideas&#x20;

One thing I'd encourage: **choose three ideas that are different from each other**—for example, a transportation app, a food-related app, and an entertainment app. That will give you and your partner more variety to discuss before committing to one.

