# Where2eat

## Who It's For

Our target audience is groups of around 4–8 people who want to eat out together but struggle to decide where to eat. Sometimes, it can take a long time to find restaurants and gather feedback from everyone. Some people may also feel uncomfortable expressing their preferences or disagreeing with others in the group.

Where2eat aims to simplify the decision-making process, reduce the time spent discussing restaurant options, and encourage everyone in the group to share their opinions and participate in making a collective decision.

## What They Get

Where2eat combines location-based restaurant discovery, restaurant information, and collaborative decision-making into a single platform. Users only need to enter a neighborhood name, and our application will generate nearby restaurant options and cuisine types. People can then make decisions together on the same platform.

Instead of searching for restaurants on a map, sharing links in a group chat, and asking everyone for their opinions, users can do all of these things within the same application.

We think existing restaurant discovery tools like Yelp are more focused on helping individuals find restaurants, while Where2eat helps a group reach a shared decision.

## Design Choices, and Why

### Where It Lives

It is a web application. We chose to make a web application because it is easier for users to access. Users can open it in their browsers without needing to download anything. This also makes it easier to share with friends when deciding where to eat.

### When It Acts

Our application starts working when users enter a group name and neighborhood. We want to generate restaurant options based on the neighborhood they enter rather than having a list of predetermined restaurants or tracking their locations.

Users also don't need to create their own accounts when using Where2eat. We only need their names. We also limit the number of restaurants shown at the final voting stage because we don't want users to feel overwhelmed by too many options.

### What It Remembers

The application uses JSON storage to remember group information and restaurant options. This allows users to access an existing group through its unique group code.

### What Happens When Things Go Wrong

We considered several situations where something might go wrong:

- If users leave a required field empty, the application asks them to complete the information.
- If the neighborhood cannot be found, the application asks users to check their spelling.
- If the restaurant API is unavailable, the application displays an error message and asks users to try again later.
- If no restaurants are found, the application suggests trying another neighborhood.

We want users to understand what went wrong and what they can do next instead of just seeing an error. We have different error messages for each type of error.

## Technical Choices, and Why

### Two Outside Resources

- **Nominatim API**: We use it to convert the neighborhood entered by the user into geographic coordinates (latitude and longitude). We chose this API because it allows users to search using familiar neighborhood names.
- **Overpass API**: We use it to retrieve nearby restaurants from OpenStreetMap based on the coordinates provided by Nominatim.

These two APIs work together to find restaurants within a 500-meter radius of the location entered by the user. We use Python to connect these two APIs and process the information we get from them.

### Depth Item: Multiuser

Our depth item is multiuser. Where2eat requires input from multiple users to get the final restaurant selection. We want everyone in the group to have a chance to share their preferences instead of having only one person make the decision for everyone.

Our application is designed for groups of around 4–8 people, but we are using three people to test our application this time.

### What We Save in JSON

We use a JSON file to store group information, including:

- Unique group ID
- Group name
- Neighborhood
- Longitude and latitude
- Restaurant options
- Cuisine types
- User names

We chose JSON because it is easy to read and allows us to save and retrieve group information without needing a separate database.

## How to Run It

1. Clone our GitHub repository:

   ```bash
   git clone https://github.com/10210508eva-svg/HCDE310.git
   ```

2. Navigate to the project folder:

   ```bash
   cd HCDE310/P3
   ```

3. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

4. Activate the virtual environment:

   **macOS:**

   ```bash
   source .venv/bin/activate
   ```

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Create a `.env` file based on `.env.example` and configure any required environment variables.

7. Run the Flask application:

   ```bash
   python app.py
   ```

8. Open the local application in your browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Deployment
No, we don't ahve it run on somewhere online, you have to run it by clone our repo
