from flask import Flask, request, jsonify

app = Flask(__name__)

# Dummy data for devices
devices = {
    'light1': {'name': 'Living Room Light', 'status': 'off'},
    'thermostat1': {'name': 'Main Thermostat', 'temperature': 20}
}

# Routes for controlling devices
@app.route('/devices/<device_id>/toggle', methods=['POST'])
def toggle_device(device_id):
    if device_id in devices:
        # Toggle device status
        if devices[device_id]['status'] == 'on':
            devices[device_id]['status'] = 'off'
        else:
            devices[device_id]['status'] = 'on'
        return jsonify({'success': True, 'message': f'{devices[device_id]["name"]} toggled'}), 200
    else:
        return jsonify({'success': False, 'error': 'Device not found'}), 404

@app.route('/devices/<device_id>/set_temperature', methods=['POST'])
def set_temperature(device_id):
    if device_id in devices:
        temperature = request.json.get('temperature')
        if temperature is not None:
            devices[device_id]['temperature'] = temperature
            return jsonify({'success': True, 'message': f'{devices[device_id]["name"]} temperature set to {temperature}'}), 200
        else:
            return jsonify({'success': False, 'error': 'Temperature not provided'}), 400
    else:
        return jsonify({'success': False, 'error': 'Device not found'}), 404

# Route for getting device status
@app.route('/devices/<device_id>', methods=['GET'])
def get_device_status(device_id):
    if device_id in devices:
        return jsonify({'success': True, 'device': devices[device_id]}), 200
    else:
        return jsonify({'success': False, 'error': 'Device not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
