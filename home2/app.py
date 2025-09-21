from flask import Flask, render_template, request, redirect
import os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = '/data/notes.txt'

def read_notes():
    notes = []
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if content:
                    notes = content.split('---\n')
        except:
            notes = []
    return notes

def write_notes(notes):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        f.write('---\n'.join(notes))

@app.route('/')
def index():
    notes = read_notes()
    return render_template('index.html', notes=notes)

@app.route('/add', methods=['POST'])
def add_note():
    note_text = request.form.get('note', '').strip()
    if note_text:
        notes = read_notes()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        notes.insert(0, f"{timestamp}: {note_text}")
        write_notes(notes)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)