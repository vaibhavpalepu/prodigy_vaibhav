# Task 02: Compatibility Testing of a Web Page

**Website:** https://shoplane-by-lassie.netlify.app  
**Name:** vaibhav palepu 
**Date:** 24-12-26

## What I am testing

I opened the Shoplane clothing website on different browsers and devices to see if the layout, links and features work the same everywhere.

## Devices and browsers I used

- Laptop (Windows): Chrome, Edge, Firefox
- Mobile (Android phone): Chrome
- Tablet: not tested
- Safari: not tested (not available on Windows)

## Results

I wrote Pass or Fail for each check.

| Check | Chrome | Firefox | Edge | Safari | Tablet | Mobile |
|---|---|---|---|---|---|---|
| Page opens properly | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Layout looks correct | Pass | Pass | Pass | Not tested | Not tested | Fail |
| Images load | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Text is readable | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Menu links work | Fail | Fail | Fail | Not tested | Not tested | Fail |
| Product page shows image, price | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Add to cart updates the cart number | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Cart opens | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Footer shows | Pass | Pass | Pass | Not tested | Not tested | Pass |
| Search works | Fail | Fail | Fail | Not tested | Not tested | Not available |

## Problems I found

### Problem 1: Search does not work

- **Where:** Chrome, Edge and Firefox on Windows
- **What happened:** I typed "shirt" in the search bar and pressed Enter. No results were shown and nothing changed on the page.
- **Screenshot:** ![Search not working](screenshots/search_issue.png)
- **How it can be fixed:** Check the JavaScript for the search bar. Make sure it runs when Enter is pressed and shows the matching products.

### Problem 2: No cart icon

- **Where:** All browsers (Chrome, Edge, Firefox, and Chrome on Android)
- **What happened:** Only a red number badge is shown at the top right, with no cart icon. The cart opens only when I click the number.
- **Screenshot:** ![Cart without icon](screenshots/chrome_windows_home.png)
- **How it can be fixed:** Add a visible cart icon next to the number, and make the whole icon clickable.

### Problem 3: Header overlaps on mobile

- **Where:** Chrome on an Android phone
- **What happened:** The red cart number overlaps the last letters of "ACCESSORIES" in the top menu.
- **Screenshot:** ![Mobile header](screenshots/mobile_chrome_home.png)
- **How it can be fixed:** Add spacing between the menu and the cart, or wrap the menu on small screens using a CSS media query.

### Problem 4: No search option on mobile

- **Where:** Chrome on an Android phone
- **What happened:** The search bar that shows on the laptop is not shown on the phone, and there is no search icon either. A phone user cannot search for products.
- **Screenshot:** ![Mobile without search](screenshots/mobile_chrome_home.png)
- **How it can be fixed:** Show the search bar on small screens, or add a search icon that opens it.

### Problem 5: Accessories page not found

- **Where:** Chrome, Edge and Firefox on Windows, and Chrome on an Android phone
- **What happened:** When I clicked ACCESSORIES in the top menu, the page showed "page not found". The CLOTHING link opened correctly.
- **Screenshot:** ![Accessories page not found](screenshots/accessories_404.png)
- **How it can be fixed:** Check the link path for Accessories and make sure the page exists on the site, or correct the link so it points to the right page.

## Other screenshots

### Edge on Windows
![Edge home page](screenshots/edge_windows_home.png)

### Firefox on Windows
![Firefox home page](screenshots/firefox_windows_home.png)

## Conclusion

The Shoplane website looks and works the same in Chrome, Edge and Firefox on Windows. Product pages, add to cart and the cart page worked in all three, so I found no desktop browser compatibility problems. The main issues are in the website itself: the Accessories link shows "page not found" on every device, the search bar does not work in any browser, and the cart has no icon. On the phone, the cart number overlaps the menu and there is no way to search. I did not test Safari or a tablet.