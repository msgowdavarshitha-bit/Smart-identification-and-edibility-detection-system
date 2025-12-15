$(document).ready(function() {
    const uploadArea = $('#uploadArea');
    const imageInput = $('#imageInput');
    const imagePreview = $('#imagePreview');
    const imagePreviewContainer = $('#imagePreviewContainer');
    const detectBtn = $('#detectBtn');
    const loader = $('#loader');
    const results = $('#results');
    const error = $('#error');

    // Drag and drop functionality
    uploadArea.on('dragover', function(e) {
        e.preventDefault();
        $(this).addClass('dragover');
    });

    uploadArea.on('dragleave', function(e) {
        e.preventDefault();
        $(this).removeClass('dragover');
    });

    uploadArea.on('drop', function(e) {
        e.preventDefault();
        $(this).removeClass('dragover');
        
        const file = e.originalEvent.dataTransfer.files[0];
        handleFile(file);
    });

    // File input change
    imageInput.on('change', function(e) {
        const file = e.target.files[0];
        handleFile(file);
    });

    // Handle file selection
    function handleFile(file) {
        if (!file) return;

        if (!file.type.match('image.*')) {
            showError('Please select an image file (JPG, JPEG, or PNG)');
            return;
        }

        const reader = new FileReader();
        reader.onload = function(e) {
            imagePreview.css('background-image', `url(${e.target.result})`);
            imagePreviewContainer.fadeIn();
            detectBtn.prop('disabled', false);
            results.hide();
            error.hide();
        };
        reader.readAsDataURL(file);
    }

    // Detect button click
    detectBtn.on('click', function() {
        const file = imageInput[0].files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append('image', file);

        // Show loader
        loader.fadeIn();
        results.hide();
        error.hide();
        detectBtn.prop('disabled', true);

        // Send request
        $.ajax({
            url: '/predict',
            type: 'POST',
            data: formData,
            processData: false,
            contentType: false,
            success: function(response) {
                loader.fadeOut();
                displayResults(response);
            },
            error: function(xhr) {
                loader.fadeOut();
                showError(xhr.responseJSON?.error || 'An error occurred during detection');
            }
        });
    });

    // Display results
    function displayResults(data) {
        const result = data.result.split('\n');
        const name = result[0];
        const confidence = result[1].replace('Confidence: ', '');

        $('#predictionTitle').text(name);
        $('#predictionConfidence').text(confidence);
        $('#edibilityStatus').text(data.edibility.status)
            .removeClass()
            .addClass('edibility-status ' + data.edibility.status.toLowerCase());
        $('#edibilityDetails').text(data.edibility.details);
        $('#nutritionDetails').text(data.nutrition);

        results.fadeIn();
        detectBtn.prop('disabled', false);
    }

    // Show error
    function showError(message) {
        error.text(message).fadeIn();
        detectBtn.prop('disabled', false);
    }

    // Add animation classes
    function addAnimationClasses() {
        $('.prediction-icon, .edibility-icon, .nutrition-icon').addClass('animate__animated animate__pulse animate__infinite');
    }

    // Initialize animations
    addAnimationClasses();
}); 