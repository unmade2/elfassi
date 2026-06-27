const fs = require('fs');
let html = fs.readFileSync('index.html', 'utf8');

html = html.replace(/<img src=\"\.\/images\/699c0fb27c6dafc0e972b9e2_testi-shap\.svg\" loading=\"lazy\" alt=\"quote\" style=\"width: 40px; margin-right: 15px;\">/g, '<img src=\"./images/logo-colored.svg\" loading=\"lazy\" alt=\"logo\" class=\"testimonial-watermark\">');

html = html.replace(/<img src=\"\.\/images\/699c0fb27c6dafc0e972b9e2_testi-shap\.svg\" loading=\"lazy\" alt=\"testi-shap\" class=\"testimonial-right-img\">/g, '<img src=\"./images/logo-colored.svg\" loading=\"lazy\" alt=\"logo\" class=\"testimonial-watermark\">');

html = html.replace(/<img src=\"\.\/images\/699c0fb27c6dafc0e972b9e2_testi-shap\.svg\" loading=\"lazy\" alt=\"testi-shap\" class=\"testimonial-right-img\" aria-hidden=\"true\">/g, '<img src=\"./images/logo-colored.svg\" loading=\"lazy\" alt=\"logo\" class=\"testimonial-watermark\" aria-hidden=\"true\">');

fs.writeFileSync('index.html', html);
console.log('Replaced all quote icons with logo-colored.svg watermark');
