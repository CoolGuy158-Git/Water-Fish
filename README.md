# [WaterFish | One web, one world, one flow](https://coolguy158-git.github.io/Water-Fish/)

![WaterFish Logo](images/waterfish.png)

---

## What

**Waterfish** is a simple Python browser I made.

It uses [TkinterWeb](https://github.com/Andereoo/TkinterWeb) as the rendering engine.

By, default it uses the [Wiby](https://wiby.me/) search engine.
This is due to the fact that TkinterWeb only supports older CSS. See: [TkinterWeb support.html](https://web.archive.org/web/20250325123206/http://tkhtml.tcl.tk/support.html)

However, you can also choose to use WaterSearch (By enabling wfsearch to True in settings.txt).
Using this homemade search engine however requires crawling it yourself, as it runs in your PC locally.

[Read more about WaterSearch](https://github.com/CoolGuy158-Git/Water-Fish/blob/main/WaterSearch.md)

As for JS, you can enable it by changing usejs to True in settings however it is very limited and has some issues (In TkinterWeb's end)

Refer to: [TkinterWeb's Javascript docs](https://tkinterweb.readthedocs.io/en/latest/javascript.html)

---

## Usage

WaterFish is  **Hobbyist**, **Experimental** browser.

And to be fair I can't really think of a reason why you would use this over Firefox or whatever,
however, it is fun to just experiment around, and feel that early 2000's web experience (Even tho the developer wasn't alive then, hehe sorry)

And it has cool hidden features, and tools, and stuff that are fun to play with, and may keep you entertained for a few minutes, because lets be honest **Your attention span is COOKED**.

You can:

- Write HTML pages using its html editor
- Run internet speed-tests
- Crawl and make your search engine smarter
- Mess around with the messy codebase
- Find Easter eggs
- And idk try to understand the logs ig, which unironically, LAGS THE BROWSER SO MUCH (Enable devopts to True in settings if you want to try)

---

## Future plans

There are two major path's i'm envisioning (mostly to experiment)

a. Either make my own HTML/CSS renderer [The plan has mostly changed, but just read this so you'll understand it a bit](https://github.com/CoolGuy158-Git/Water-Fish/blob/main/InkSquid.md)

b. A more realistic plan: Fork TkinterWeb, and modify it to fit my browser's needs

Ofcourse im not sure if my stupidly low developing skills can actually achieve either of these two,
but ehh.

---

## Notes

- The Security features are not perfect or great as they just perform checks on the url itself, not the page content, same as for Safe Mode
- When downloading via WfGet you do have to understand that it doesn't perform checks on the files, best it does is check if it's binary and warns you it is
- For mp4 play (Enable by setting playvideo to True in settings), it downloads the **entire** mp4 file from the site and deletes it after playing rather than streaming it, so make sure to only view small, safe files, and those you have permission to **download**