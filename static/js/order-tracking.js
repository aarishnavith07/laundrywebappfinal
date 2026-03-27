function startTracking(orderId) {
    console.log("Starting tracking for order " + orderId);

    const socket = io();

    socket.on('connect', () => {
        console.log("Connected to SocketIO server.");
        socket.emit('join_order', { order_id: orderId });
    });

    socket.on('order_update', (data) => {
        if (data.order_id == orderId) {
            console.log("Order update received: ", data);
            const statusElement = document.getElementById('current-status');
            if (statusElement) {
                statusElement.innerText = data.status;
            }
            // Optionally reload page to update the whole timeline 
            // In a real app we would append to the DOM dynamically
            window.location.reload();
        }
    });

    // Fallback polling just in case socket fails
    setInterval(() => {
        fetch(`/tracking/api/status/${orderId}`)
            .then(response => response.json())
            .then(data => {
                if (data.error) return;
                const statusElement = document.getElementById('current-status');
                if (statusElement && statusElement.innerText !== data.status) {
                    statusElement.innerText = data.status;
                    window.location.reload();
                }
            })
            .catch(err => console.error(err));
    }, 15000);
}
