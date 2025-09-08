USE code321;

-- 1. Create roles table (if not exists)
CREATE TABLE IF NOT EXISTS roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL UNIQUE,
    role_description TEXT,
    is_default BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Create permissions table
CREATE TABLE IF NOT EXISTS permissions (
    permission_id INT AUTO_INCREMENT PRIMARY KEY,
    permission_name VARCHAR(100) NOT NULL UNIQUE,
    permission_description TEXT,
    category VARCHAR(50)
);

-- 3. Create role_permissions junction table
CREATE TABLE IF NOT EXISTS role_permissions (
    role_id INT,
    permission_id INT,
    PRIMARY KEY (role_id, permission_id),
    FOREIGN KEY (role_id) REFERENCES roles(role_id) ON DELETE CASCADE,
    FOREIGN KEY (permission_id) REFERENCES permissions(permission_id) ON DELETE CASCADE
);

-- 4. Create menu_items table for dynamic menu management
CREATE TABLE IF NOT EXISTS menu_items (
    menu_id INT AUTO_INCREMENT PRIMARY KEY,
    menu_name VARCHAR(100) NOT NULL,
    menu_url VARCHAR(200),
    menu_icon VARCHAR(50),
    parent_id INT DEFAULT 0,
    display_order INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    permission_required VARCHAR(100),
    FOREIGN KEY (parent_id) REFERENCES menu_items(menu_id) ON DELETE CASCADE
);

-- 5. Modify existing tUser table to fit new schema
ALTER TABLE tUser 
    MODIFY COLUMN userid INT AUTO_INCREMENT,
    MODIFY COLUMN roleid INT,
    ADD COLUMN first_name VARCHAR(100),
    ADD COLUMN last_name VARCHAR(100),
    ADD COLUMN is_active BOOLEAN DEFAULT TRUE,
    ADD COLUMN last_login TIMESTAMP NULL,
    ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ADD COLUMN updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    ADD FOREIGN KEY (roleid) REFERENCES roles(role_id);

-- 6. Insert default roles
INSERT INTO roles (role_name, role_description, is_default) VALUES
('Super Administrator', 'Has full access to all system features', FALSE),
('Administrator', 'Can manage users and content', FALSE),
('Moderator', 'Can moderate content and manage basic user functions', FALSE),
('User', 'Regular user with basic access', TRUE),
('Application User', 'Can access specific application features like profile and reporting', FALSE)
ON DUPLICATE KEY UPDATE role_description=VALUES(role_description);

-- 7. Insert common permissions
INSERT INTO permissions (permission_name, permission_description, category) VALUES
('user_create', 'Create new users', 'User Management'),
('user_read', 'View users', 'User Management'),
('user_update', 'Edit users', 'User Management'),
('user_delete', 'Delete users', 'User Management'),
('user_manage_roles', 'Manage user roles', 'User Management'),
('content_create', 'Create content', 'Content Management'),
('content_edit', 'Edit content', 'Content Management'),
('content_delete', 'Delete content', 'Content Management'),
('system_settings', 'Manage system settings', 'System'),
('view_reports', 'View system reports', 'Reports'),
('access_application_menu', 'Can see the Application menu', 'Application'),
('view_user_profile', 'Can view their own user profile page', 'Application'),
('view_application_reports', 'Can view the application-specific reporting page', 'Application')
ON DUPLICATE KEY UPDATE permission_description=VALUES(permission_description);

-- 8. Assign permissions to Super Administrator role
INSERT INTO role_permissions (role_id, permission_id)
SELECT r.role_id, p.permission_id 
FROM roles r, permissions p 
WHERE r.role_name = 'Super Administrator'
ON DUPLICATE KEY UPDATE role_id=VALUES(role_id);

-- 8b. Assign permissions to the new Application User role
INSERT INTO role_permissions (role_id, permission_id)
SELECT r.role_id, p.permission_id
FROM roles r
JOIN permissions p ON p.permission_name IN ('access_application_menu', 'view_user_profile', 'view_application_reports')
WHERE r.role_name = 'Application User'
ON DUPLICATE KEY UPDATE role_id=VALUES(role_id);

-- 9. Insert menu items
INSERT INTO menu_items (menu_name, menu_url, menu_icon, parent_id, display_order, permission_required) VALUES
('Dashboard', '/', 'fas fa-home', 0, 1, NULL),
('User Management', '#', 'fas fa-users', 0, 2, 'user_read'),
('All Users', '/admin/users', 'fas fa-list', 2, 1, 'user_read'),
('Add User', '/admin/users/add', 'fas fa-plus', 2, 2, 'user_create'),
('Roles & Permissions', '/admin/roles', 'fas fa-shield-alt', 2, 3, 'user_manage_roles'),
('Application', '#', 'fas fa-window-restore', 0, 3, 'access_application_menu'),
('User Profile', '/app/profile', 'fas fa-user-circle', 6, 1, 'view_user_profile'),
('Reporting', '/app/reports', 'fas fa-chart-pie', 6, 2, 'view_application_reports'),
('Content', '#', 'fas fa-file', 0, 4, 'content_read'),
('Reports', '#', 'fas fa-chart-bar', 0, 5, 'view_reports'),
('System', '#', 'fas fa-cog', 0, 6, 'system_settings')
ON DUPLICATE KEY UPDATE menu_url=VALUES(menu_url);
