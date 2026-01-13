# Habit Tracker with Pixela

Track your daily habits and goals using Pixela's pixel graph visualization API. Build streaks and monitor your progress!

## Features

- **Pixel Graph Visualization**: Beautiful graph representation of daily activity
- **Pixela API Integration**: Cloud-based habit tracking
- **Daily Updates**: Log activity for any habit you want to track
- **Progress Tracking**: Visual representation of your commitment
- **Multiple Habits**: Support for different types of habits
- **Streaks**: See your consistency over time

## How to Use

1. **Get Pixela Account**:
   - Visit: <https://pixe.la/>
   - Create account and get your token

2. **Update credentials** in `main.py`:

   ```python
   USERNAME = 'your_username'
   TOKEN = "your_token"
   ```

3. **Create graphs** for different habits:
   - Qur'an reading (minutes)
   - Exercise (minutes)
   - Study (hours)
   - Meditation (minutes)

4. **Log daily activity**: Add entries each day

5. **View progress**: Check your graph at: <https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}>

## File Structure

```
day37_habit tracker/
└── main.py              # Main application
```

## Requirements

- Python 3.x
- requests

## Installation

```bash
pip install requests
```

## Pixela API

### Main Endpoints

**Create User**

```
POST https://pixe.la/v1/users
```

**Create Graph**

```
POST https://pixe.la/v1/users/{USERNAME}/graphs
```

**Add Pixel (Log Activity)**

```
POST https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}
```

**Update Pixel**

```
PUT https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{DATE}
```

**Delete Pixel**

```
DELETE https://pixe.la/v1/users/{USERNAME}/graphs/{GRAPH_ID}/{DATE}
```

## Graph Configuration

```python
graph_config = {
    'id': 'graph1',
    'name': "Qur'an reading graph",
    'unit': 'Min',
    "type": 'int',
    "color": 'shibafu',
}
```

### Color Options

- shibafu (green)
- momiji (red)
- sora (blue)
- ichou (yellow)
- ajisai (purple)
- kaminari (yellow/black)
- ohgan (brown)
- botamochi (pink)

## How It Works

1. User creates account on Pixela website
2. Script authenticates using token
3. Creates graph(s) for specific habits
4. Logs daily activity by adding pixels
5. Pixela visualizes progress in calendar format
6. Each pixel color intensity shows activity level

## Example Workflow

```python
# Create user (one time)
user_params = {
    'token': TOKEN,
    'username': USERNAME,
    "agreeTermsOfService": 'yes',
    "notMinor": 'yes',
}
requests.post(url=pixela_endpoint, json=user_params)

# Create graph (one time)
requests.post(url=graph_endpoint, json=graph_config, headers=headers)

# Add daily entry
pixel_data = {
    'date': '20231215',
    'quantity': '60',
}
requests.post(url=pixel_endpoint, json=pixel_data, headers=headers)
```

## Visualization Example

Your habit graph will look like a GitHub contribution calendar, showing:

- Days with no activity (light color)
- Days with activity (darker color)
- Activity intensity (darker = more activity)

## Security

⚠️ **Important**: Keep your token secret!

- Never share your Pixela token
- Don't commit credentials to version control
- Use environment variables for production

## Configuration Tips

- **Unit**: Use appropriate units (Min, Hours, pages, km, etc.)
- **Type**: 'int' for counting, 'float' for measurements
- **Color**: Choose color that motivates you
- **Graph ID**: Keep it simple and memorable

## Habit Ideas to Track

- 📖 Reading (pages or minutes)
- 🏃 Exercise (minutes or km)
- 📚 Study (hours)
- 🧘 Meditation (minutes)
- 💧 Water intake (cups)
- ✍️ Writing (words)
- 🎵 Music practice (minutes)
- 🏠 Chores (points)

## Viewing Your Graph

After creating entries, view your progress:

```
https://pixe.la/v1/users/YOUR_USERNAME/graphs/GRAPH_ID
```

## API Rate Limits

- Free tier: No strict rate limit mentioned
- Friendly API: Reasonable usage expected
- Recommended: 1 request per second maximum

## Notes

- Dates must be in YYYYMMDD format
- Quantity must match your graph type (int or float)
- Can update past entries
- Perfect for habit formation tracking
- Great for motivation visualization

Start tracking your habits today! 📊
