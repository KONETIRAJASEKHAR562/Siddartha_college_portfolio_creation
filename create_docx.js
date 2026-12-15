const { Document, Packer, Paragraph, HeadingLevel } = require('docx');
const fs = require('fs');

// Read markdown content
const markdown = fs.readFileSync('PORTFOLIO_STRATEGY_AND_CONTINUATION.md', 'utf-8');

// Split into lines and process
const lines = markdown.split('\n');
const docChildren = [];

for (const line of lines) {
    if (line.match(/^##\s/)) {
        docChildren.push(new Paragraph({ text: line.replace(/^##\s/, ''), heading: HeadingLevel.HEADING_2 }));
    } else if (line.match(/^###\s/)) {
        docChildren.push(new Paragraph({ text: line.replace(/^###\s/, ''), heading: HeadingLevel.HEADING_3 }));
    } else if (line.match(/^####\s/)) {
        docChildren.push(new Paragraph({ text: line.replace(/^####\s/, ''), heading: HeadingLevel.HEADING_4 }));
    } else if (line.trim() === '---') {
        docChildren.push(new Paragraph({ border: { bottom: { color: 'auto', size: 6 } } }));
    } else if (line.trim()) {
        docChildren.push(new Paragraph(line));
    }
}

const doc = new Document({
    sections: [{
        properties: {
            page: { size: { width: 12240, height: 15840 } }
        },
        children: docChildren
    }]
});

Packer.toBlob(doc).then(blob => {
    fs.writeFileSync('Portfolio_Strategy_And_Continuation.docx', blob);
    console.log('DOCX created successfully!');
});
