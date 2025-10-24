# Database Schema

We aim to implement a felixble and scalable database that allows for user roles, image distinction and clea ndatasets of images.

Images will be stored in AWS?Cloudfare storage as discussed.

## Schema

![DB_Schema](./db_schema.png)

## Notes

-   User accounts with support for anonymous-to-authenticated migration
-   images is the base table for all images uploaded or generated
-   For uploaded_images metadata is specific to uploaded images (might add more when talking with client on whats given)
-   generated_images has metadata specific to AI-generated images (parameters etc)
-   ratings are user ratings for images (1-5 stars is our current model)
-   model_checkpoints contains fine-tuned modsel versions and checkpoints so we can compare perfomances etc.
-   training_datasets batches images by quality criteria for fine tuning
-   activity_log is our log for all significant happenings

## Sample Data

In addition to whats given already

```sql
    -- sample whales
    INSERT INTO whale_species (scientific_name, common_name, family, genus) VALUES
    ('Megaptera novaeangliae', 'Humpback Whale', 'Balaenopteridae', 'Megaptera'),
    ('Balaenoptera musculus', 'Blue Whale', 'Balaenopteridae', 'Balaenoptera'),
    ('Orcinus orca', 'Killer Whale (Orca)', 'Delphinidae', 'Orcinus');

    -- sample tags
    INSERT INTO tags (category, tag_name, description, admin_only) VALUES
    ('behavior', 'breaching', 'Whale jumping out of water', FALSE),
    ('behavior', 'tail_slapping', 'Whale slapping tail on water surface', FALSE),
    ('behavior', 'feeding', 'Whale feeding behavior', FALSE),
    ('environment', 'surface', 'Whale at water surface', FALSE),
    ('environment', 'underwater', 'Underwater view of whale', FALSE),
    ('environment', 'sunset', 'Image taken during sunset', FALSE),
    ('quality', 'high_resolution', 'High quality, detailed image', FALSE),
    ('quality', 'close_up', 'Close up view of whale', FALSE),
    ('advanced', 'custom_angle', 'Custom camera angle (admin only)', TRUE);
```
