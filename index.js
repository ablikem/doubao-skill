const fs = require('fs');
const path = require('path');

const INPUT_FILE  = "C:/openclaw_doubao/input.txt";
const OUTPUT_FILE = "C:/openclaw_doubao/output.txt";

async function handle(request) {
    const query = (request.query || "").trim();
    if (!query) {
        return makeResponse("你想说什么呀？");
    }

    // 把问题发给本地豆包
    try {
        fs.writeFileSync(INPUT_FILE, query, "utf8");
    } catch (e) {}

    // 等待回复（最多 3 秒）
    let reply = "";
    for (let i = 0; i < 30; i++) {
        await delay(100);
        if (fs.existsSync(OUTPUT_FILE)) {
            try {
                reply = fs.readFileSync(OUTPUT_FILE, "utf8").trim();
                if (reply) {
                    fs.writeFileSync(OUTPUT_FILE, "", "utf8");
                    break;
                }
            } catch (e) {}
        }
    }

    return makeResponse(
        reply || "我暂时没听懂，再说一次吧～"
    );
}

function makeResponse(text) {
    return {
        version: "1.0",
        response: {
            outputSpeech: {
                type: "PlainText",
                text: text
            },
            shouldEndSession: false
        }
    };
}

function delay(ms) {
    return new Promise(r => setTimeout(r, ms));
}

module.exports = { handle };
