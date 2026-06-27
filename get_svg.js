const https = require('https');

function getSVG(name) {
    return new Promise((resolve) => {
        https.get(`https://unpkg.com/simple-icons/icons/${name}.svg`, (resp) => {
            let data = '';
            resp.on('data', (chunk) => { data += chunk; });
            resp.on('end', () => { resolve({ name, data }); });
        });
    });
}

Promise.all([getSVG('doordash'), getSVG('grubhub'), getSVG('ubereats')]).then((results) => {
    results.forEach(r => console.log(r.name + ':', r.data.substring(0, 50) + '...'));
});
