import pandas as pd

# Create sample data for testing
data = {
    'title': [
        '10 Amazing Health Benefits of Green Tea',
        '5 Easy Yoga Poses for Beginners',
        'Quick and Healthy Breakfast Ideas',
        'Essential Skincare Routine for Glowing Skin',
        'Budget-Friendly Home Decor Ideas',
        'Top 10 Productivity Apps for 2024',
        'Delicious Smoothie Recipes for Weight Loss',
        'Simple Morning Meditation Techniques',
        'Best Workout Routines for Busy People',
        'Healthy Meal Prep Ideas for the Week'
    ],
    'keywords': [
        'green tea health benefits wellness',
        'yoga beginner poses fitness',
        'healthy breakfast recipes nutrition',
        'skincare routine beauty tips',
        'home decor budget interior design',
        'productivity apps time management',
        'smoothie recipes weight loss healthy',
        'meditation mindfulness morning routine',
        'workout routines fitness busy schedule',
        'meal prep healthy eating planning'
    ],
    'metadata': [
        'Healthy lifestyle tips for better living and wellness',
        'Simple yoga exercises for daily wellness and flexibility',
        'Morning meal ideas for busy people on the go',
        'Daily skincare steps for healthy and glowing skin',
        'Affordable ways to beautify and organize your home',
        'Digital tools to boost productivity and efficiency',
        'Nutritious smoothie recipes for healthy weight management',
        'Mindfulness practices for a peaceful start to your day',
        'Effective workout routines that fit into busy schedules',
        'Healthy meal preparation strategies for the whole week'
    ],
    'link': [
        'https://example.com/green-tea-benefits',
        'https://example.com/beginner-yoga',
        'https://example.com/healthy-breakfast',
        'https://example.com/skincare-routine',
        'https://example.com/home-decor',
        'https://example.com/productivity-apps',
        'https://example.com/smoothie-recipes',
        'https://example.com/meditation-techniques',
        'https://example.com/workout-routines',
        'https://example.com/meal-prep-ideas'
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to Excel file
df.to_excel('sample_data.xlsx', index=False)
print("Sample data created successfully!")
print(f"Created {len(df)} sample pins")
print("\nColumns:", list(df.columns))
print("\nFirst few rows:")
print(df.head())
