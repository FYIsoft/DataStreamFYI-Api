const puppeteer = require('puppeteer');

async function testUI() {
    console.log('Starting UI validation with Puppeteer...');

    const browser = await puppeteer.launch();
    const page = await browser.newPage();

    try {
        // Test index page loads
        console.log('Testing index page...');
        await page.goto('http://localhost:5000', { waitUntil: 'networkidle2' });

        // Check page title
        const title = await page.title();
        console.log(`Page title: ${title}`);

        // Check if main elements exist
        const h1 = await page.$eval('h1', el => el.textContent);
        console.log(`Main heading: ${h1}`);

        // Check if form exists
        const form = await page.$('form');
        console.log(`Form exists: ${form !== null}`);

        // Check if dropdowns exist
        const companySelect = await page.$('select[name="company"]');
        const yearSelect = await page.$('select[name="year"]');
        const periodSelect = await page.$('select[name="period"]');

        console.log(`Company dropdown exists: ${companySelect !== null}`);
        console.log(`Year dropdown exists: ${yearSelect !== null}`);
        console.log(`Period dropdown exists: ${periodSelect !== null}`);

        // Take screenshot
        await page.screenshot({path: 'index_page.png', fullPage: true});
        console.log('Screenshot saved as index_page.png');

        // Test that Chart.js is loaded
        const chartJs = await page.evaluate(() => {
            return typeof Chart !== 'undefined';
        });
        console.log(`Chart.js loaded: ${chartJs}`);

        console.log('UI validation completed successfully!');

    } catch (error) {
        console.error('UI validation failed:', error.message);
    } finally {
        await browser.close();
    }
}

// Only run if called directly
if (require.main === module) {
    testUI().catch(console.error);
}

module.exports = { testUI };