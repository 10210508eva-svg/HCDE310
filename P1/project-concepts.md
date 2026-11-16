# Project Concepts

## Concept 1: Sun Break Alert

**Data we use / API:** Open-Meteo, Seattle Open Data: Picnic Sites

### What is it
It is a weather notification app that monitors hourly weather forecasts and notifies users when a short period of sunshine is coming. It provides user-specific sunshine hours and also recommends nearby parks and outdoor spaces where people can go and enjoy the sunshine.

### Who is it for
Our target audience is university students who spend most of their day indoors studying or working. Since Washington has long rainy and cloudy seasons, this app recommends times and locations for them to enjoy some sunlight.

### What value it adds
Seattle has a lot of rainy and cloudy days, so people might miss short periods of sunshine that may last only about an hour per day. Most weather apps show only the general weather for the day, but our Sun Break Alert provides specific times and nearby parks or outdoor places for users to catch the sunshine.

### Which depth item it will use
**Act over time.** The app will continuously check weather forecasts and send notifications when sunshine is coming. It also recommends nearby parks or outdoor locations based on the user's location, so users know when and where to enjoy the sunshine.

### Key moment and User flow + states
![Sun Break Alert key moment](sunbreakalert.png)

### What would AI be good and bad at in building it?
AI would be good at writing the code that reads Open-Meteo's cloud data and find the nearest park from the lad & long, sending the scheduled alerts but probably not that good at deciding what actually counts as the "sun break" or how much cloud cover is clear enough

## Concept 2: Group Restaurant Picker

**API:** Nominatim, Overpass API (OpenStreetMap)

### What is it
It is a web app that helps a group of friends decide where to eat together. Everyone can enter their preferences on cuisine, location, and budget, and the app will recommend restaurants based on everyone's preferences.

### Who is it for
Groups of friends who want to eat out together but have different ideas about where and what to eat. It is useful for people who spend a lot of time deciding where to eat and still can't make a decision.

### What value it adds
Group Restaurant Picker compares everyone's needs and finds a restaurant that works for the whole group. Instead of sending lots of restaurants back and forth to each other, people have one place to put their ideas, which makes the decision process easier and quicker.

### Which depth item it will use
**Multiplayer.** We allow multiple people to enter their restaurant preferences, and the app finds a restaurant that satisfies the group. More than one person will use it together to pick a good restaurant.

### Key moment and User flow + states
![Group Restaurant Picker key moment](grouprestaurantpicker.png)

### What would AI be good and bad at in building it?
AI would be good at building the voting page and checking the votes that comes, but it would not be good at handling some messy social aspect like for example what happens when there's a tie, or when someone is vegetarian
---

## Concept 3: Fridge Food and Recipe Matcher

You type or scan the barcode of something in your fridge → Open Food Facts tells you what it is (and its nutrition) → TheMealDB finds recipes using it.

**API:** TheMealDB (filter by ingredient), Open Food Facts (nutrition facts)

### What is it
It is a web app that helps users find recipes based on the ingredients they have at home. You can enter ingredients or scan their barcodes. The app will identify their nutritional information and generate recipes for you.

### Who is it for
People who have just started cooking for themselves, have limited cooking experience, and aren't sure how to turn leftover ingredients into a meal. It is also useful for students who want to understand the nutritional value of the food they eat and make healthier food choices without spending too much money on groceries.

### What value it adds
People sometimes buy ingredients but don't know how to cook them, and they end up wasting them and throwing them away. This app helps people discover new recipes based on the ingredients they already have and learn nutrition information about their food. It is a good tool for people to learn more about nutrition and reduce food waste.

### Which depth item it will use
**Many lenses.** We use recipe recommendations and nutrition information in this web app. Users can understand both the nutritional value of their food and how they can use it to make a meal.

### Key moment and User flow + states
![Fridge Food and Recipe Matcher key moment](recipe.png)

### What would AI be good and bad at in building it?
AI would be good at connecting the Open Food Facts and MealDB API, but bad at matching product names to recipe ingredients exactly, and also match how much the user has in the fridge with the one needed for the recipe