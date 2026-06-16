USE library_management;

INSERT INTO books
(
title,
shelf_code,
author,
category,
published_date,
arrival_date
)
VALUES
(
'Python Programming',
'A1',
'Guido van Rossum',
'Programming',
'2023-01-01',
CURDATE()
);

INSERT INTO members
(
name,
phone,
age,
gender,
email,
card_issue_date,
card_expiry_date
)
VALUES
(
'BSDK',
'9876543210',
22,
'M',
'bsdk@example.com',
CURDATE(),
DATE_ADD(CURDATE(), INTERVAL 1 YEAR)
);