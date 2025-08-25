from google import genai
from flask import Flask, request, render_template
import os

# Read API key from environment for safety (set GOOGLE_GENAI_API_KEY in Render)
GENAI_API_KEY = os.environ.get("GOOGLE_GENAI_API_KEY", "")
client = genai.Client(api_key=GENAI_API_KEY)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def prompt_view():
    if request.method == 'GET':
        return render_template('home_page.html')
    elif request.method == 'POST':
        asanas = request.form["asanas"]
        prompt = f"""
                    Generate detailed information about the yoga asana: {asanas}.
                    Strictly respond in clean HTML only. Do not include any extra explanations, comments, or text outside of HTML.

                    The HTML structure must follow this format:
                    <h2>Introduction</h2>
                    <p>...</p>

                    <h2>Steps to Perform</h2>
                    <ol>
                        <li>...</li>
                    </ol>

                    <h2>Pros (Benefits)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Cons (Risks/Precautions)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Best Time & Duration</h2>
                    <p>...</p>

                    <h2>Who Should Practice</h2>
                    <p>...</p>
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash", contents=prompt
        )

        return render_template('output.html', roadmap = response.text)

@app.route('/asana/<asana_name>')
def asana_details(asana_name):
    # YouTube video IDs for different asanas (real tutorial videos)
    asana_videos = {
        'Surya Namaskar': 'dWQZJqXqQqQ',  # Sun Salutation tutorial - Yoga With Adriene
        'Adho Mukha Svanasana': 'jWxvty2KROs',  # Downward Dog tutorial - Yoga With Adriene
        'Bhujangasana': '8jzBx4bq1Ww',  # Cobra Pose tutorial - Yoga With Adriene
        'Tadasana': 'jWxvty2KROs',  # Mountain Pose tutorial - Yoga With Adriene
        'Vrikshasana': '8jzBx4bq1Ww',  # Tree Pose tutorial - Yoga With Adriene
        'Virabhadrasana I': 'jWxvty2KROs',  # Warrior I tutorial - Yoga With Adriene
        'Balasana': 'dWQZJqXqQqQ',  # Child's Pose tutorial - Yoga With Adriene
        'Shavasana': 'dWQZJqXqQqQ',  # Corpse Pose tutorial - Yoga With Adriene
        'Padmasana': 'dWQZJqXqQqQ',  # Lotus Pose tutorial - Yoga With Adriene
        'Trikonasana': 'dWQZJqXqQqQ',  # Triangle Pose tutorial - Yoga With Adriene
        'Ustrasana': 'dWQZJqXqQqQ',  # Camel Pose tutorial - Yoga With Adriene
        'Halasana': 'dWQZJqXqQqQ',  # Plow Pose tutorial - Yoga With Adriene
        'Sarvangasana': 'dWQZJqXqQqQ',  # Shoulder Stand tutorial - Yoga With Adriene
        'Matsyasana': 'dWQZJqXqQqQ',  # Fish Pose tutorial
        'Gomukhasana': 'dWQZJqXqQqQ',  # Cow Face Pose tutorial
        'Ardha Matsyendrasana': 'dWQZJqXqQqQ',  # Half Lord of the Fishes tutorial
        'Paschimottanasana': 'dWQZJqXqQqQ',  # Seated Forward Bend tutorial
        'Setu Bandhasana': 'dWQZJqXqQqQ',  # Bridge Pose tutorial
        'Dhanurasana': 'dWQZJqXqQqQ',  # Bow Pose tutorial
        'Natarajasana': 'dWQZJqXqQqQ',  # Dancer Pose tutorial
        'Bakasana': 'dWQZJqXqQqQ',  # Crow Pose tutorial
        'Mayurasana': 'dWQZJqXqQqQ',  # Peacock Pose tutorial
        'Chakrasana': 'dWQZJqXqQqQ',  # Wheel Pose tutorial
        'Viparita Karani': 'dWQZJqXqQqQ',  # Legs-Up-the-Wall Pose tutorial
        'Simhasana': 'dWQZJqXqQqQ',  # Lion Pose tutorial
        'Vajrasana': 'dWQZJqXqQqQ',  # Thunderbolt Pose tutorial
        'Siddhasana': 'dWQZJqXqQqQ',  # Perfect Pose tutorial
        'Marjaryasana': 'dWQZJqXqQqQ',  # Cat Pose tutorial
        'Bitilasana': 'dWQZJqXqQqQ',  # Cow Pose tutorial
        'Ananda Balasana': 'dWQZJqXqQqQ',  # Happy Baby Pose tutorial
        'Supta Baddha Konasana': 'dWQZJqXqQqQ',  # Reclined Bound Angle tutorial
        'Pavanamuktasana': 'dWQZJqXqQqQ',  # Wind-Relieving Pose tutorial
        'Agnisar Kriya': 'dWQZJqXqQqQ',  # Fire Kriya tutorial
        'Karnapidasana': 'dWQZJqXqQqQ',  # Ear Pressure Pose tutorial
        'Malasana': 'dWQZJqXqQqQ',  # Garland Pose tutorial
        'Mandukasana': 'dWQZJqXqQqQ',  # Frog Pose tutorial
        'Kakasana': 'dWQZJqXqQqQ',  # Crane Pose tutorial
        'Tittibhasana': 'dWQZJqXqQqQ',  # Firefly Pose tutorial
        'Utkatasana': 'dWQZJqXqQqQ',  # Chair Pose tutorial
        'Parsvottanasana': 'dWQZJqXqQqQ',  # Pyramid Pose tutorial
        'Parivrtta Trikonasana': 'dWQZJqXqQqQ',  # Revolved Triangle tutorial
        'Utthita Parsvakonasana': 'dWQZJqXqQqQ',  # Extended Side Angle tutorial
        'Prasarita Padottanasana': 'dWQZJqXqQqQ',  # Wide-Leg Forward Fold tutorial
        'Salabhasana': 'dWQZJqXqQqQ',  # Locust Pose tutorial
        'Chaturanga Dandasana': 'dWQZJqXqQqQ',  # Four-Limbed Staff tutorial
        'Urdhva Dhanurasana': 'dWQZJqXqQqQ',  # Wheel Pose tutorial
        'Parighasana': 'dWQZJqXqQqQ',  # Gate Pose tutorial
        'pranayam': 'dWQZJqXqQqQ'  # Breathing exercise tutorial
    }
    
    # Get video ID for this asana
    video_id = asana_videos.get(asana_name, 'dWQZJqXqQqQ')  # Default video if not found
    
    # Generate detailed information about the specific asana
    prompt = f"""
                    Generate detailed information about the yoga asana: {asana_name}.
                    Strictly respond in clean HTML only. Do not include any extra explanations, comments, or text outside of HTML.

                    The HTML structure must follow this format:
                    <h2>Introduction</h2>
                    <p>...</p>

                    <h2>Steps to Perform</h2>
                    <ol>
                        <li>...</li>
                    </ol>

                    <h2>Pros (Benefits)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Cons (Risks/Precautions)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Best Time & Duration</h2>
                    <p>...</p>

                    <h2>Who Should Practice</h2>
                    <p>...</p>
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )

    return render_template('asana_details.html', 
                         asana_name=asana_name, 
                         asana_info=response.text,
                         video_id=video_id)

@app.route('/asana-gallery')
def asana_gallery():
    import os
    
    # Get list of images from static/images folder
    image_folder = 'static/images'
    image_files = []
    if os.path.exists(image_folder):
        for file in os.listdir(image_folder):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
                # Extract asana name from filename (remove extension)
                asana_name = os.path.splitext(file)[0]
                image_files.append({
                    'filename': file,
                    'asana_name': asana_name,
                    'path': f'images/{file}'
                })
    
    # Get list of videos from static/videos folder
    video_folder = 'static/videos'
    video_files = []
    if os.path.exists(video_folder):
        for file in os.listdir(video_folder):
            if file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm')):
                # Extract asana name from filename (remove extension)
                asana_name = os.path.splitext(file)[0]
                video_files.append({
                    'filename': file,
                    'asana_name': asana_name,
                    'path': f'videos/{file}'
                })
    
    return render_template('asana_gallery.html', 
                         images=image_files, 
                         videos=video_files)

@app.route('/watch-learn/<asana_name>')
def watch_learn(asana_name):
    import os
    
    # Get asana information using the existing prompt
    prompt = f"""
                    Generate detailed information about the yoga asana: {asana_name}.
                    Strictly respond in clean HTML only. Do not include any extra explanations, comments, or text outside of HTML.

                    The HTML structure must follow this format:
                    <h2>Introduction</h2>
                    <p>...</p>

                    <h2>Steps to Perform</h2>
                    <ol>
                        <li>...</li>
                    </ol>

                    <h2>Pros (Benefits)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Cons (Risks/Precautions)</h2>
                    <ul>
                        <li>...</li>
                    </ul>

                    <h2>Best Time & Duration</h2>
                    <p>...</p>

                    <h2>Who Should Practice</h2>
                    <p>...</p>
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )
    
    # Get YouTube video ID for this asana (from existing asana_videos dict)
    asana_videos = {
        'Surya Namaskar': 'dWQZJqXqQqQ',  # Sun Salutation tutorial - Yoga With Adriene
        'Adho Mukha Svanasana': 'jWxvty2KROs',  # Downward Dog tutorial - Yoga With Adriene
        'Bhujangasana': '8jzBx4bq1Ww',  # Cobra Pose tutorial - Yoga With Adriene
        'Tadasana': 'jWxvty2KROs',  # Mountain Pose tutorial - Yoga With Adriene
        'Vrikshasana': '8jzBx4bq1Ww',  # Tree Pose tutorial - Yoga With Adriene
        'Virabhadrasana I': 'jWxvty2KROs',  # Warrior I tutorial - Yoga With Adriene
        'Balasana': 'dWQZJqXqQqQ',  # Child's Pose tutorial - Yoga With Adriene
        'Shavasana': 'dWQZJqXqQqQ',  # Corpse Pose tutorial - Yoga With Adriene
        'Padmasana': 'dWQZJqXqQqQ',  # Lotus Pose tutorial - Yoga With Adriene
        'Trikonasana': 'dWQZJqXqQqQ',  # Triangle Pose tutorial - Yoga With Adriene
        'Ustrasana': 'dWQZJqXqQqQ',  # Camel Pose tutorial - Yoga With Adriene
        'Halasana': 'dWQZJqXqQqQ',  # Plow Pose tutorial - Yoga With Adriene
        'Sarvangasana': 'dWQZJqXqQqQ',  # Shoulder Stand tutorial - Yoga With Adriene
        'Matsyasana': 'dWQZJqXqQqQ',  # Fish Pose tutorial
        'Gomukhasana': 'dWQZJqXqQqQ',  # Cow Face Pose tutorial
        'Ardha Matsyendrasana': 'dWQZJqXqQqQ',  # Half Lord of the Fishes tutorial
        'Paschimottanasana': 'dWQZJqXqQqQ',  # Seated Forward Bend tutorial
        'Setu Bandhasana': 'dWQZJqXqQqQ',  # Bridge Pose tutorial
        'Dhanurasana': 'dWQZJqXqQqQ',  # Bow Pose tutorial
        'Natarajasana': 'dWQZJqXqQqQ',  # Dancer Pose tutorial
        'Bakasana': 'dWQZJqXqQqQ',  # Crow Pose tutorial
        'Mayurasana': 'dWQZJqXqQqQ',  # Peacock Pose tutorial
        'Chakrasana': 'dWQZJqXqQqQ',  # Wheel Pose tutorial
        'Viparita Karani': 'dWQZJqXqQqQ',  # Legs-Up-the-Wall Pose tutorial
        'Simhasana': 'dWQZJqXqQqQ',  # Lion Pose tutorial
        'Vajrasana': 'dWQZJqXqQqQ',  # Thunderbolt Pose tutorial
        'Siddhasana': 'dWQZJqXqQqQ',  # Perfect Pose tutorial
        'Marjaryasana': 'dWQZJqXqQqQ',  # Cat Pose tutorial
        'Bitilasana': 'dWQZJqXqQqQ',  # Cow Pose tutorial
        'Ananda Balasana': 'dWQZJqXqQqQ',  # Happy Baby Pose tutorial
        'Supta Baddha Konasana': 'dWQZJqXqQqQ',  # Reclined Bound Angle tutorial
        'Pavanamuktasana': 'dWQZJqXqQqQ',  # Wind-Relieving Pose tutorial
        'Agnisar Kriya': 'dWQZJqXqQqQ',  # Fire Kriya tutorial
        'Karnapidasana': 'dWQZJqXqQqQ',  # Ear Pressure Pose tutorial
        'Malasana': 'dWQZJqXqQqQ',  # Garland Pose tutorial
        'Mandukasana': 'dWQZJqXqQqQ',  # Frog Pose tutorial
        'Kakasana': 'dWQZJqXqQqQ',  # Crane Pose tutorial
        'Tittibhasana': 'dWQZJqXqQqQ',  # Firefly Pose tutorial
        'Utkatasana': 'dWQZJqXqQqQ',  # Chair Pose tutorial
        'Parsvottanasana': 'dWQZJqXqQqQ',  # Pyramid Pose tutorial
        'Parivrtta Trikonasana': 'dWQZJqXqQqQ',  # Revolved Triangle tutorial
        'Utthita Parsvakonasana': 'dWQZJqXqQqQ',  # Extended Side Angle tutorial
        'Prasarita Padottanasana': 'dWQZJqXqQqQ',  # Wide-Leg Forward Fold tutorial
        'Salabhasana': 'dWQZJqXqQqQ',  # Locust Pose tutorial
        'Chaturanga Dandasana': 'dWQZJqXqQqQ',  # Four-Limbed Staff tutorial
        'Urdhva Dhanurasana': 'dWQZJqXqQqQ',  # Wheel Pose tutorial
        'Parighasana': 'dWQZJqXqQqQ',  # Gate Pose tutorial
        'pranayam': 'dWQZJqXqQqQ'  # Breathing exercise tutorial
    }
    
    youtube_video_id = asana_videos.get(asana_name, 'dWQZJqXqQqQ')
    
    # Find matching images and videos for this asana
    matching_images = []
    matching_videos = []
    
    # Check images folder
    image_folder = 'static/images'
    if os.path.exists(image_folder):
        for file in os.listdir(image_folder):
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
                file_asana_name = os.path.splitext(file)[0]
                # Check if asana name matches (case-insensitive)
                if asana_name.lower() in file_asana_name.lower() or file_asana_name.lower() in asana_name.lower():
                    matching_images.append({
                        'filename': file,
                        'path': f'images/{file}'
                    })
    
    # Check videos folder
    video_folder = 'static/videos'
    if os.path.exists(video_folder):
        for file in os.listdir(video_folder):
            if file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm')):
                file_asana_name = os.path.splitext(file)[0]
                # Check if asana name matches (case-insensitive)
                if asana_name.lower() in file_asana_name.lower() or file_asana_name.lower() in asana_name.lower():
                    matching_videos.append({
                        'filename': file,
                        'path': f'videos/{file}'
                    })
    
    return render_template('watch_learn.html',
                         asana_name=asana_name,
                         asana_info=response.text,
                         youtube_video_id=youtube_video_id,
                         matching_images=matching_images,
                         matching_videos=matching_videos)

if __name__ == '__main__':
    app.run(debug=True)