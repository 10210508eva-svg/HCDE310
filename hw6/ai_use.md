How do I make sure that when a user refreshes the web doesn't restart?
A redirect is the server telling the browser: "Go to this other page instead." The browser then opens the new address by itself.

In /create, after the group is saved, the code does:

python
return redirect(f"/group/{group_id}")

So Charlene clicks Create → the server saves the group → it tells her browser "go to /group/k7f2a9" → her browser opens the group page.

Why redirect, instead of just showing the group page right away?

The address bar changes to /group/k7f2a9. That's the link she copies and shares. Without the redirect, the address would still say /create, which friends can't use.
Refreshing is safe. /create is a POST that saves something. If the page stayed on /create and she pressed refresh, the browser would send the form again and create a second group. After a redirect, refreshing just reloads the group page.

Analogy: at a restaurant counter, you place your order (POST), and they say "go wait at table 12" (redirect). You go to table 12, and if you get up and come back, you're still at table 12; you don't place the order again.