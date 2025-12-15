$(document).ready(function () {
    // Init
    $('.image-section').hide();
    $('.loader').hide();
    $('#result').hide();
    $('#error').hide();

    // Smooth scrolling for navigation links
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        var target = $(this.hash);
        if (target.length) {
            $('html, body').animate({
                scrollTop: target.offset().top - 70
            }, 1000);
        }
    });

    // Drag and drop functionality
    const dropZone = document.getElementById('drop-zone');
    
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, highlight, false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, unhighlight, false);
    });

    function highlight(e) {
        dropZone.classList.add('dragover');
    }

    function unhighlight(e) {
        dropZone.classList.remove('dragover');
    }

    dropZone.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }

    function handleFiles(files) {
        if (files.length > 0) {
            const file = files[0];
            if (file.type.match('image.*')) {
                const input = document.getElementById('imageUpload');
                const dataTransfer = new DataTransfer();
                dataTransfer.items.add(file);
                input.files = dataTransfer.files;
                readURL(input);
                $('.image-section').fadeIn(500);
                $('#btn-predict').fadeIn(500);
                $('#result').hide();
                $('#error').hide();
            } else {
                showError('Please upload an image file (PNG, JPG, or JPEG)');
            }
        }
    }

    // Upload Preview
    function readURL(input) {
        if (input.files && input.files[0]) {
            var reader = new FileReader();
            reader.onload = function (e) {
                $('#imagePreview').css('background-image', 'url(' + e.target.result + ')');
                $('#imagePreview').hide();
                $('#imagePreview').fadeIn(650);
            }
            reader.readAsDataURL(input.files[0]);
        }
    }

    $("#imageUpload").change(function () {
        $('.image-section').fadeIn(500);
        $('#btn-predict').fadeIn(500);
        $('#result').hide();
        $('#error').hide();
        readURL(this);
    });

    // Predict
    $('#btn-predict').click(function () {
        var form_data = new FormData($('#upload-file')[0]);

        // Show loading animation
        $(this).fadeOut(300);
        $('.loader').fadeIn(300);
        $('#result').hide();
        $('#error').hide();

        // Make prediction by calling api /predict
        $.ajax({
            type: 'POST',
            url: '/predict',
            data: form_data,
            contentType: false,
            cache: false,
            processData: false,
            async: true,
            success: function (response) {
                // Get and display the result
                $('.loader').fadeOut(300);
                $('#btn-predict').fadeIn(300);
                
                if (response.error) {
                    showError(response.error);
                } else {
                    showResult(response.result);
                }
                console.log('Success!');
            },
            error: function (xhr, status, error) {
                $('.loader').fadeOut(300);
                $('#btn-predict').fadeIn(300);
                showError(xhr.responseJSON?.error || error || 'Unknown error occurred');
                console.error('Error:', error);
            }
        });
    });

    function showResult(result) {
        // Parse the result string to extract prediction and confidence
        const lines = result.split('\n');
        const prediction = lines[0].trim();
        const confidence = lines[1] ? lines[1].trim() : '';

        // Get edibility information
        const edibilityInfo = getEdibilityInfo(prediction);
        const nutritionInfo = getNutritionInfo(prediction);

        // Update the result box with the new format
        $('.prediction-title').text(prediction);
        $('.prediction-confidence').text(confidence);
        
        // Update edibility information
        $('.edibility-status').text(edibilityInfo.status);
        $('.edibility-details').text(edibilityInfo.details);
        
        // Update nutrition information
        $('.nutrition-details').text(nutritionInfo);

        // Show the result with animation
        $('#result')
            .removeClass('animate__animated animate__fadeIn')
            .hide()
            .fadeIn(500)
            .addClass('animate__animated animate__fadeIn');
    }

    function getEdibilityInfo(item) {
        const edibilityData = {
            // Fruits
            'apple': {
                status: 'Edible',
                details: 'Apples are safe to eat raw. Remove seeds before consumption. Rich in fiber and vitamin C.'
            },
            'banana': {
                status: 'Edible',
                details: 'Bananas are safe to eat raw. Peel before eating. High in potassium and energy.'
            },
            'orange': {
                status: 'Edible',
                details: 'Oranges are safe to eat raw. Peel and remove seeds. Rich in vitamin C and antioxidants.'
            },
            'strawberry': {
                status: 'Edible',
                details: 'Strawberries are safe to eat raw. Wash thoroughly before eating. High in vitamin C and antioxidants.'
            },
            'grape': {
                status: 'Edible',
                details: 'Grapes are safe to eat raw. Wash before eating. Good source of antioxidants and vitamins.'
            },
            'watermelon': {
                status: 'Edible',
                details: 'Watermelon is safe to eat raw. Remove seeds if desired. High in water content and vitamins.'
            },
            'mango': {
                status: 'Edible',
                details: 'Mangoes are safe to eat raw. Peel and remove pit. Rich in vitamins A and C.'
            },
            'pineapple': {
                status: 'Edible',
                details: 'Pineapple is safe to eat raw. Remove outer skin and core. Contains bromelain enzyme.'
            },
            'pear': {
                status: 'Edible',
                details: 'Pears are safe to eat raw. Remove seeds. Good source of fiber and vitamins.'
            },
            'kiwi': {
                status: 'Edible',
                details: 'Kiwi is safe to eat raw. Can be eaten with or without skin. High in vitamin C.'
            },

            // Vegetables
            'carrot': {
                status: 'Edible',
                details: 'Carrots are safe to eat raw or cooked. Wash thoroughly. Rich in vitamin A and fiber.'
            },
            'tomato': {
                status: 'Edible',
                details: 'Tomatoes are safe to eat raw or cooked. Remove stem. Rich in lycopene and vitamin C.'
            },
            'potato': {
                status: 'Edible when cooked',
                details: 'Potatoes must be cooked before eating. Remove green parts and sprouts. Contains solanine when raw.'
            },
            'cucumber': {
                status: 'Edible',
                details: 'Cucumbers are safe to eat raw. Wash thoroughly. High in water content and vitamins.'
            },
            'broccoli': {
                status: 'Edible',
                details: 'Broccoli is safe to eat raw or cooked. Wash thoroughly. Rich in vitamins and minerals.'
            },
            'spinach': {
                status: 'Edible',
                details: 'Spinach is safe to eat raw or cooked. Wash thoroughly. High in iron and vitamins.'
            },
            'bell pepper': {
                status: 'Edible',
                details: 'Bell peppers are safe to eat raw or cooked. Remove seeds and stem. Rich in vitamin C.'
            },
            'onion': {
                status: 'Edible',
                details: 'Onions are safe to eat raw or cooked. Remove outer skin. Contains beneficial sulfur compounds.'
            },
            'garlic': {
                status: 'Edible',
                details: 'Garlic is safe to eat raw or cooked. Remove outer skin. Contains allicin with health benefits.'
            },
            'mushroom': {
                status: 'Caution required',
                details: 'Only eat properly identified mushrooms. Many wild varieties are poisonous. Cook before eating.'
            },
            'eggplant': {
                status: 'Edible when cooked',
                details: 'Eggplant should be cooked before eating. Contains solanine when raw. Rich in antioxidants.'
            },
            'zucchini': {
                status: 'Edible',
                details: 'Zucchini is safe to eat raw or cooked. Wash thoroughly. Low in calories, high in water content.'
            },
            'cauliflower': {
                status: 'Edible',
                details: 'Cauliflower is safe to eat raw or cooked. Wash thoroughly. Rich in vitamins and fiber.'
            },
            'lettuce': {
                status: 'Edible',
                details: 'Lettuce is safe to eat raw. Wash thoroughly. High in water content and vitamins.'
            },
            'celery': {
                status: 'Edible',
                details: 'Celery is safe to eat raw. Wash thoroughly. Low in calories, high in water content.'
            }
        };

        // Default response for unknown items
        const defaultResponse = {
            status: 'Unknown',
            details: 'Please consult a reliable source for edibility information.'
        };

        // Convert item to lowercase and remove any extra spaces
        const normalizedItem = item.toLowerCase().trim();
        
        // Return the edibility information or default response
        return edibilityData[normalizedItem] || defaultResponse;
    }

    function getNutritionInfo(item) {
        const nutritionData = {
            // Fruits
            'apple': 'Rich in fiber, vitamin C, and antioxidants. Good for heart health, digestion, and immune system. Contains pectin which helps lower cholesterol.',
            'banana': 'High in potassium, vitamin B6, and fiber. Good for heart health, energy, and muscle function. Contains tryptophan which helps with mood regulation.',
            'orange': 'Excellent source of vitamin C, fiber, and antioxidants. Good for immune system, skin health, and iron absorption. Contains flavonoids with anti-inflammatory properties.',
            'strawberry': 'Rich in vitamin C, manganese, and antioxidants. Good for heart health, blood sugar regulation, and skin health. Contains ellagic acid with anti-cancer properties.',
            'grape': 'Good source of antioxidants, vitamins C and K, and resveratrol. Good for heart health, brain function, and immune system. Contains polyphenols with anti-inflammatory properties.',
            'watermelon': 'High in water content, vitamins A and C, and lycopene. Good for hydration, heart health, and skin health. Contains citrulline which may help with muscle recovery.',
            'mango': 'Rich in vitamins A and C, fiber, and antioxidants. Good for eye health, immune system, and digestion. Contains mangiferin with anti-inflammatory properties.',
            'pineapple': 'High in vitamin C, manganese, and bromelain enzyme. Good for digestion, immune system, and bone health. Contains anti-inflammatory compounds.',
            'pear': 'Good source of fiber, vitamin C, and copper. Good for digestion, heart health, and immune system. Contains antioxidants with anti-inflammatory properties.',
            'kiwi': 'Excellent source of vitamin C, fiber, and potassium. Good for immune system, digestion, and heart health. Contains actinidin enzyme which aids protein digestion.',

            // Vegetables
            'carrot': 'Excellent source of vitamin A, fiber, and antioxidants. Good for eye health, immune system, and skin health. Contains beta-carotene with anti-cancer properties.',
            'tomato': 'Rich in lycopene, vitamin C, and potassium. Good for heart health, skin health, and cancer prevention. Contains antioxidants with anti-inflammatory properties.',
            'potato': 'Good source of vitamin C, potassium, and fiber. Provides energy, supports immune system, and helps with blood pressure regulation. Contains resistant starch when cooled.',
            'cucumber': 'High in water content, vitamin K, and antioxidants. Good for hydration, bone health, and skin health. Contains cucurbitacins with anti-cancer properties.',
            'broccoli': 'Rich in vitamins C and K, fiber, and sulforaphane. Good for bone health, immune system, and cancer prevention. Contains compounds that support detoxification.',
            'spinach': 'Excellent source of iron, vitamins A and K, and antioxidants. Good for blood health, bone health, and eye health. Contains lutein and zeaxanthin for vision.',
            'bell pepper': 'Rich in vitamin C, vitamin A, and antioxidants. Good for immune system, eye health, and skin health. Contains capsaicin with anti-inflammatory properties.',
            'onion': 'Good source of vitamin C, fiber, and sulfur compounds. Good for heart health, immune system, and bone health. Contains quercetin with anti-inflammatory properties.',
            'garlic': 'Rich in allicin, vitamin C, and selenium. Good for heart health, immune system, and blood pressure. Contains compounds with antimicrobial properties.',
            'mushroom': 'Low in calories, high in protein and various vitamins. Good for immune system, brain health, and energy production. Contains beta-glucans with immune-boosting properties.',
            'eggplant': 'Good source of fiber, antioxidants, and nasunin. Good for heart health, brain function, and blood sugar control. Contains chlorogenic acid with anti-inflammatory properties.',
            'zucchini': 'Low in calories, high in water content and fiber. Good for weight management, digestion, and heart health. Contains lutein for eye health.',
            'cauliflower': 'Rich in fiber, vitamins C and K, and antioxidants. Good for brain health, digestion, and immune system. Contains sulforaphane with anti-cancer properties.',
            'lettuce': 'High in water content, vitamin K, and antioxidants. Good for hydration, bone health, and sleep regulation. Contains lactucarium with calming properties.',
            'celery': 'Low in calories, high in water content and fiber. Good for hydration, digestion, and blood pressure. Contains apigenin with anti-inflammatory properties.'
        };

        // Convert item to lowercase and remove any extra spaces
        const normalizedItem = item.toLowerCase().trim();
        
        // Return the nutrition information or default message
        return nutritionData[normalizedItem] || 'Nutritional information not available for this item.';
    }

    function showError(error) {
        $('#error')
            .text('Error: ' + error)
            .removeClass('animate__animated animate__fadeIn')
            .hide()
            .fadeIn(500)
            .addClass('animate__animated animate__fadeIn');
    }

    // Add animation to features on scroll
    $(window).scroll(function() {
        $('.feature').each(function() {
            var elementTop = $(this).offset().top;
            var viewportTop = $(window).scrollTop();
            var viewportBottom = viewportTop + $(window).height();
            
            if (elementTop < viewportBottom - 50) {
                $(this).addClass('animate__animated animate__fadeInUp');
            }
        });
    });
});
