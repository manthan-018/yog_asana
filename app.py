from google import genai
from flask import Flask, request, render_template, session
import os

# Initialize GenAI client
client = genai.Client(api_key="AIzaSyCkElnWlwRaytlYxatvAZvZJJS6hmojIhA")

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for session support


@app.route('/', methods=['GET', 'POST'])
def prompt_view():
    if request.method == 'GET':
        return render_template('home_page.html')
    elif request.method == 'POST':
        asanas = request.form["asanas"]  # Get the selected asana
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
        # Store roadmap and asana_name in session
        session['roadmap'] = response.text
        session['asana_name'] = asanas
        return render_template('output.html', roadmap=response.text, asana_name=asanas)


@app.route('/asana-gallery')
def asana_gallery():
    asana_name = request.args.get('asana')  # Get asana name from query parameter
    images = []
    image_folder = os.path.join(app.static_folder, 'images')

    # Allowed image extensions
    allowed_exts = ('.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.tiff', '.svg')

    # Search for matching files
    if asana_name and os.path.exists(image_folder):
        for file_name in os.listdir(image_folder):
            if asana_name.lower() in file_name.lower() and file_name.lower().endswith(allowed_exts):
                display_name = os.path.splitext(file_name)[0].replace('_', ' ')
                images.append({
                    'path': f"images/{file_name}",
                    'display_name': display_name
                })

    return render_template('asana_gallery.html', images=images, asana_name=asana_name)


@app.route('/yoga-plan')
def yoga_plan():
    roadmap = session.get('roadmap', '')
    asana_name = session.get('asana_name', 'Unknown Asana')
    return render_template('output.html', roadmap=roadmap, asana_name=asana_name)


if __name__ == '__main__':
    app.run(debug=True)
