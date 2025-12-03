const SHA256 = require("crypto-js/sha256");
const crypto = require('crypto');




function objectToQueryParams(obj) {
    let params = [];
    for (let key in obj) {
        if (obj.hasOwnProperty(key)) {
            let data = encodeURIComponent(obj[key]) == "null" ? "" : encodeURIComponent(obj[key]);
            params.push(`${encodeURIComponent(key)}=${data}`);
        }
    }
    return params.join('&');
}




function t_01_rsa_handle_data(e, publicKey) {
    const maxMessageLength = 214;
    const r_array_data_buffer = [];
    const i_array_rsa_data = [];

    const o_all_length = e.length;
    const a = Math.ceil(o_all_length / maxMessageLength) || 1;
    const s = Math.ceil(o_all_length / a || 1);

    if (a === 1) {
        r_array_data_buffer.push(e);
    } else {
        for (let u = 0; u < a; u++)
            r_array_data_buffer.push(e.slice(u * s, (u + 1) * s));
    }

    for (let c = 0; c < r_array_data_buffer.length; c++)
        i_array_rsa_data.push(crypto.publicEncrypt(publicKey, r_array_data_buffer[c]));

    let total_len = 0;
    for (let i = 0; i < i_array_rsa_data.length; i++)
        total_len += i_array_rsa_data[i].length;

    let rsa_data = new Uint8Array(total_len);
    let last = 0;

    for (let i = 0; i < i_array_rsa_data.length; i++) {
        rsa_data.set(i_array_rsa_data[i], last);
        last += i_array_rsa_data[i].length;
    }

    return Buffer.from(rsa_data).toString("base64");
}



function encryptRequest(data, publicKey) {
    const msg = objectToQueryParams(data);
    const hash = SHA256(msg).toString();
    data._signature = hash;

    const dataStr = JSON.stringify(data);
    const buff = Buffer.from(dataStr);
    const encrypted = t_01_rsa_handle_data(buff, publicKey);
    return JSON.stringify({ encrypted });
}


module.exports = {
    encryptRequest
};
