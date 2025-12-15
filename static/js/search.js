$(document).ready(function() {
    // Initialize search functionality
    const searchInput = $('#searchInput');
    const searchResults = $('#searchResults');
    const historyList = $('#historyList');
    let searchTimeout;

    // Load history on page load
    loadHistory();

    // Search functionality
    searchInput.on('input', function() {
        clearTimeout(searchTimeout);
        const query = $(this).val().toLowerCase();

        if (query.length < 2) {
            searchResults.empty().hide();
            return;
        }

        searchTimeout = setTimeout(() => {
            searchItems(query);
        }, 300);
    });

    function searchItems(query) {
        // Get all items from the database
        $.get('/api/items', function(items) {
            const results = items.filter(item => 
                item.name.toLowerCase().includes(query)
            );

            displaySearchResults(results);
        });
    }

    function displaySearchResults(results) {
        searchResults.empty();

        if (results.length === 0) {
            searchResults.append('<div class="no-results">No items found</div>');
        } else {
            results.forEach(item => {
                const resultItem = $(`
                    <div class="search-result-item" data-item="${item.name}">
                        <i class="fas ${getItemIcon(item.name)}"></i>
                        <span>${item.name}</span>
                    </div>
                `);
                resultItem.click(() => showItemDetails(item));
                searchResults.append(resultItem);
            });
        }

        searchResults.show();
    }

    function loadHistory() {
        $.get('/api/history', function(history) {
            historyList.empty();

            if (history.length === 0) {
                historyList.append('<div class="no-history">No detection history available</div>');
                return;
            }

            history.forEach(item => {
                const historyItem = $(`
                    <div class="history-item">
                        <div class="history-item-image">
                            <img src="${item.image_url}" alt="${item.name}">
                        </div>
                        <div class="history-item-info">
                            <h4>${item.name}</h4>
                            <p>Detected on: ${new Date(item.timestamp).toLocaleString()}</p>
                            <p>Confidence: ${item.confidence}%</p>
                        </div>
                        <button class="btn btn-info btn-sm view-details" data-item="${item.name}">
                            View Details
                        </button>
                    </div>
                `);

                historyItem.find('.view-details').click(() => showItemDetails(item));
                historyList.append(historyItem);
            });
        });
    }

    function showItemDetails(item) {
        const modal = $('#itemDetailsModal');
        const content = modal.find('.item-details-content');

        // Get detailed information
        $.get(`/api/items/${item.name}`, function(details) {
            content.html(`
                <div class="item-details">
                    <div class="item-header">
                        <i class="fas ${getItemIcon(item.name)} fa-3x"></i>
                        <h3>${item.name}</h3>
                    </div>
                    
                    <div class="item-section">
                        <h4><i class="fas fa-utensils"></i> Edibility Information</h4>
                        <div class="edibility-status ${details.edibility.status.toLowerCase()}">
                            ${details.edibility.status}
                        </div>
                        <p>${details.edibility.details}</p>
                    </div>

                    <div class="item-section">
                        <h4><i class="fas fa-heartbeat"></i> Nutritional Information</h4>
                        <p>${details.nutrition}</p>
                    </div>

                    <div class="item-section">
                        <h4><i class="fas fa-chart-line"></i> Detection History</h4>
                        <div class="detection-stats">
                            <div class="stat">
                                <span class="stat-value">${details.detection_count}</span>
                                <span class="stat-label">Total Detections</span>
                            </div>
                            <div class="stat">
                                <span class="stat-value">${details.average_confidence}%</span>
                                <span class="stat-label">Average Confidence</span>
                            </div>
                        </div>
                    </div>
                </div>
            `);

            modal.modal('show');
        });
    }

    function getItemIcon(itemName) {
        // Map items to appropriate icons
        const iconMap = {
            'apple': 'fa-apple-alt',
            'banana': 'fa-banana',
            'carrot': 'fa-carrot',
            'tomato': 'fa-tomato',
            // Add more mappings as needed
        };

        return iconMap[itemName.toLowerCase()] || 'fa-leaf';
    }
}); 