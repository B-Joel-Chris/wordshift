from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import os
import sys
import tempfile
import shutil

# Add parent directory to path to import main.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import process_documents

app = Flask(__name__)
CORS(app)

@app.route('/api/process', methods=['POST'])
def process():
    if 'sourceFile' not in request.files or 'targetFile' not in request.files:
        return jsonify({'error': 'Missing files'}), 400
    
    source_file = request.files['sourceFile']
    target_file = request.files['targetFile']
    font_name = request.form.get('fontName', 'Times New Roman')
    font_size = int(request.form.get('fontSize', 12))
    
    # Create a temporary directory for processing
    with tempfile.TemporaryDirectory() as temp_dir:
        source_path = os.path.join(temp_dir, 'source.docx')
        target_path = os.path.join(temp_dir, 'target.docx')
        output_path = os.path.join(temp_dir, 'output.docx')
        
        source_file.save(source_path)
        target_file.save(target_path)
        
        try:
            process_documents(source_path, target_path, output_path, font_name, font_size)
            
            if os.path.exists(output_path):
                return send_file(output_path, as_attachment=True, download_name='processed_document.docx')
            else:
                return jsonify({'error': 'Processing failed to generate output'}), 500
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
