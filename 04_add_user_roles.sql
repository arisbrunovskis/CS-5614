USE ChessPGNDatabase;

-- Add a role column for two application user levels.
ALTER TABLE Users
ADD COLUMN Role VARCHAR(20) NOT NULL DEFAULT 'user';

-- Make your main account the administrator.
-- Change 'aris' if your actual username is different.
UPDATE Users
SET Role = 'admin'
WHERE Username = 'aris';

-- Any other existing users remain standard users because the default is 'user'.
SELECT UserID, Username, Role
FROM Users
ORDER BY UserID;