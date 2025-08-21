document.getElementById('firewallToggle').addEventListener('click', function() {
    let current = this.textContent.includes('OFF') ? 'ON' : 'OFF';
    this.textContent = 'Firewall: ' + current;
});

document.getElementById('recordBtn').addEventListener('click', function() {
    alert('Recording feature will be implemented using Web Audio API');
});

document.getElementById('voiceUpload').addEventListener('change', function() {
    alert('Voice upload feature placeholder');
});
