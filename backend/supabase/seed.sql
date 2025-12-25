-- Seed data for EcoLoop whale species database
-- Run this after migrations: supabase db reset

-- ============================================
-- Seed Whale Species
-- ============================================

INSERT INTO whale_species (scientific_name, common_name, family, genus, description, characteristics) VALUES
(
    'Megaptera novaeangliae',
    'Humpback Whale',
    'Balaenopteridae',
    'Megaptera',
    'The humpback whale is a species of baleen whale known for its distinctive body shape, long pectoral fins, and complex vocalizations.',
    '{
        "average_length": "12-16 meters",
        "average_weight": "25-30 metric tons",
        "distinctive_features": ["Long pectoral fins", "Knobby head", "Black and white coloration"],
        "habitat": "Worldwide oceans",
        "conservation_status": "Least Concern",
        "diet": "Krill, small fish",
        "lifespan": "45-50 years"
    }'::jsonb
),
(
    'Balaenoptera musculus',
    'Blue Whale',
    'Balaenopteridae',
    'Balaenoptera',
    'The blue whale is the largest animal ever known to have lived on Earth, reaching lengths of up to 30 meters.',
    '{
        "average_length": "24-27 meters",
        "average_weight": "100-120 metric tons",
        "distinctive_features": ["Massive size", "Blue-gray coloration", "Mottled pattern"],
        "habitat": "All major oceans",
        "conservation_status": "Endangered",
        "diet": "Primarily krill",
        "lifespan": "80-90 years"
    }'::jsonb
),
(
    'Orcinus orca',
    'Orca',
    'Delphinidae',
    'Orcinus',
    'The orca, or killer whale, is a toothed whale and the largest member of the dolphin family. Highly intelligent and social.',
    '{
        "average_length": "6-8 meters",
        "average_weight": "3-5 metric tons",
        "distinctive_features": ["Black and white coloration", "Tall dorsal fin", "White eye patches"],
        "habitat": "All oceans, most common in coastal areas",
        "conservation_status": "Data Deficient",
        "diet": "Fish, marine mammals, sea birds",
        "lifespan": "50-80 years"
    }'::jsonb
),
(
    'Delphinapterus leucas',
    'Beluga Whale',
    'Monodontidae',
    'Delphinapterus',
    'The beluga whale is a small, white whale known for its distinctive color and bulbous forehead called a melon.',
    '{
        "average_length": "4-5 meters",
        "average_weight": "1-1.5 metric tons",
        "distinctive_features": ["All-white coloration", "No dorsal fin", "Bulbous forehead"],
        "habitat": "Arctic and sub-Arctic waters",
        "conservation_status": "Near Threatened",
        "diet": "Fish, crustaceans, mollusks",
        "lifespan": "35-50 years"
    }'::jsonb
),
(
    'Eschrichtius robustus',
    'Gray Whale',
    'Eschrichtiidae',
    'Eschrichtius',
    'The gray whale is a baleen whale known for one of the longest migrations of any mammal, traveling up to 12,000 miles round trip.',
    '{
        "average_length": "11-15 meters",
        "average_weight": "15-33 metric tons",
        "distinctive_features": ["Gray coloration with white patches", "No dorsal fin", "Barnacle-covered skin"],
        "habitat": "North Pacific Ocean",
        "conservation_status": "Least Concern",
        "diet": "Bottom-dwelling amphipods",
        "lifespan": "55-70 years"
    }'::jsonb
),
(
    'Physeter macrocephalus',
    'Sperm Whale',
    'Physeteridae',
    'Physeter',
    'The sperm whale is the largest toothed whale and has the largest brain of any animal. Known for deep diving abilities.',
    '{
        "average_length": "16-20 meters",
        "average_weight": "35-45 metric tons",
        "distinctive_features": ["Massive square head", "Dark gray coloration", "Wrinkled skin"],
        "habitat": "Deep waters worldwide",
        "conservation_status": "Vulnerable",
        "diet": "Primarily giant squid",
        "lifespan": "60-70 years"
    }'::jsonb
);

-- ============================================
-- Seed Default User (for development)
-- ============================================

INSERT INTO users (id, username, email, role, organization, bio) VALUES
(
    '155f77ff-b1f2-40d4-9b7d-d37884f04b8d',
    'dev_user',
    'dev@ecoloop.local',
    'researcher',
    'EcoLoop Development',
    'Default development user for testing'
) ON CONFLICT (id) DO NOTHING;

-- ============================================
-- Seed Tags for Structured Prompts
-- ============================================

INSERT INTO tags (category, tag_name, description, admin_only) VALUES
-- Behavior tags
('behavior', 'breaching', 'Whale jumping out of water', false),
('behavior', 'tail_slapping', 'Whale slapping tail on water surface', false),
('behavior', 'spy_hopping', 'Whale vertically rising to look above surface', false),
('behavior', 'feeding', 'Whale actively feeding', false),
('behavior', 'swimming', 'Whale swimming normally', false),

-- Environment tags
('environment', 'ocean_surface', 'At or near the ocean surface', false),
('environment', 'underwater', 'Below the surface', false),
('environment', 'deep_water', 'In deep ocean waters', false),
('environment', 'coastal', 'Near coastline', false),
('environment', 'arctic', 'In arctic or icy waters', false),

-- Lighting/Quality tags
('quality', 'golden_hour', 'During sunrise or sunset', false),
('quality', 'aerial_view', 'View from above (drone/aircraft)', false),
('quality', 'close_up', 'Close-up detailed shot', false),
('quality', 'wide_angle', 'Wide landscape shot', false),
('quality', 'high_quality', 'High resolution and quality', false),

-- Weather tags
('weather', 'calm_water', 'Calm, smooth water surface', false),
('weather', 'rough_seas', 'Choppy or rough water', false),
('weather', 'sunny', 'Clear sunny day', false),
('weather', 'overcast', 'Cloudy or overcast sky', false),

-- Group behavior
('social', 'solo', 'Single whale', false),
('social', 'pod', 'Group of whales', false),
('social', 'mother_calf', 'Mother with calf', false);

-- ============================================
-- Create Storage Bucket (if not exists)
-- ============================================

-- Note: This is handled by Supabase Storage API
-- You'll need to create the "Images" bucket via the Supabase dashboard or API
-- Make sure it's set to PUBLIC for signed URLs to work

-- ============================================
-- Set up RLS Policies (Development-friendly)
-- ============================================

-- For development, we'll be permissive
-- In production, tighten these based on user roles

-- Allow all reads on whale_species
ALTER TABLE whale_species ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow public read access on whale_species"
    ON whale_species FOR SELECT
    USING (true);

-- Allow authenticated users to insert/read their own prompts
ALTER TABLE prompts ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can read all prompts"
    ON prompts FOR SELECT
    USING (true);

CREATE POLICY "Users can create prompts"
    ON prompts FOR INSERT
    WITH CHECK (auth.uid()::text::uuid = user_id);

-- Allow authenticated users to insert/read images
ALTER TABLE images ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can read approved images"
    ON images FOR SELECT
    USING (status = 'approved' OR auth.uid()::text::uuid = user_id);

CREATE POLICY "Users can create images"
    ON images FOR INSERT
    WITH CHECK (auth.uid()::text::uuid = user_id);

-- Allow reads on generated_images
ALTER TABLE generated_images ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can read all generated_images"
    ON generated_images FOR SELECT
    USING (true);

CREATE POLICY "Users can create generated_images"
    ON generated_images FOR INSERT
    WITH CHECK (true);

-- Allow reads on uploaded_images
ALTER TABLE uploaded_images ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can read all uploaded_images"
    ON uploaded_images FOR SELECT
    USING (true);

-- Allow all operations on tags (read-only for most users)
ALTER TABLE tags ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Allow public read access on tags"
    ON tags FOR SELECT
    USING (true);

-- ============================================
-- Verification Queries
-- ============================================

-- Count seeded data
-- SELECT 'whale_species', COUNT(*) FROM whale_species
-- UNION ALL
-- SELECT 'tags', COUNT(*) FROM tags
-- UNION ALL
-- SELECT 'users', COUNT(*) FROM users;
