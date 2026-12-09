SELECT m.name AS member, i.name AS item, i.price
FROM watchlists w
JOIN members m ON m.id = w.member_id
JOIN items   i ON i.id = w.item_id
ORDER BY m.name, i.name;
