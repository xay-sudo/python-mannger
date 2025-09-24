from flask import Flask, jsonify, request, render_template, abort

app = Flask(__name__)

# In-memory database to store project status (replace with a real DB for production)
projects = {
    "WebApp1": {"status": "stopped"},
    "DataProcessor": {"status": "running"},
    "TestRunner": {"status": "stopped"},
}


# --- Frontend Route ---

@app.route('/')
def index():
    """Serves the main HTML page."""
    return render_template('index.html')


# --- API Routes ---

@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Get a list of all projects and their status."""
    return jsonify(projects)


@app.route('/api/projects', methods=['POST'])
def add_project():
    """Add a new project."""
    data = request.get_json()
    if not data or 'name' not in data:
        abort(400, description="Missing 'name' in request body.")

    name = data['name']
    if name in projects:
        abort(409, description=f"Project '{name}' already exists.")

    projects[name] = {"status": "stopped"}
    return jsonify({"message": f"Project '{name}' added.", "project": {name: projects[name]}}), 201


@app.route('/api/projects/<string:name>', methods=['DELETE'])
def delete_project(name):
    """Delete an existing project."""
    if name not in projects:
        abort(404, description=f"Project '{name}' not found.")

    del projects[name]
    return '', 204  # 204 No Content is standard for a successful DELETE


@app.route('/api/projects/<string:name>/start', methods=['POST'])
def start_project(name):
    """Sets a project's status to 'running'."""
    if name not in projects:
        abort(404, description=f"Project '{name}' not found.")

    projects[name]['status'] = 'running'
    print(f"Simulating START for project: {name}")
    return jsonify({name: projects[name]})


@app.route('/api/projects/<string:name>/stop', methods=['POST'])
def stop_project(name):
    """Sets a project's status to 'stopped'."""
    if name not in projects:
        abort(404, description=f"Project '{name}' not found.")

    projects[name]['status'] = 'stopped'
    print(f"Simulating STOP for project: {name}")
    return jsonify({name: projects[name]})


@app.route('/api/projects/<string:name>/restart', methods=['POST'])
def restart_project(name):
    """Sets a project's status to 'stopped', then 'running'."""
    if name not in projects:
        abort(404, description=f"Project '{name}' not found.")

    # Simulate a quick stop and start
    projects[name]['status'] = 'stopped'
    print(f"Simulating RESTART (stop) for project: {name}")
    projects[name]['status'] = 'running'
    print(f"Simulating RESTART (start) for project: {name}")
    return jsonify({name: projects[name]})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)