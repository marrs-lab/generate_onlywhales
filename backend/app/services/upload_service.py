from logging import getLogger
from typing import Optional
from uuid import UUID, uuid4

from fastapi import HTTPException, status

from app.db.supabase.sb_images_repo import SupabaseImagesRepository
from app.db.supabase.sb_uploaded_images_repo import SupabaseUploadedImagesRepository
from app.db.supabase.sb_whale_species_repo import SupabaseWhaleSpeciesRepository
from app.models.enum_types import PublicImageStatusEnum
from app.models.images_model import ImagesInsert
from app.models.uploaded_images_model import UploadedImagesInsert
from app.services.supabase_storage_service import supabase_storage

logger = getLogger(__name__)


class UploadService:
    def __init__(
        self,
        images_repo: Optional[SupabaseImagesRepository] = None,
        uploaded_repo: Optional[SupabaseUploadedImagesRepository] = None,
        species_repo: Optional[SupabaseWhaleSpeciesRepository] = None,
    ):
        self.images_repo = images_repo or SupabaseImagesRepository()
        self.uploaded_repo = uploaded_repo or SupabaseUploadedImagesRepository()
        self.species_repo = species_repo or SupabaseWhaleSpeciesRepository()

    async def _resolve_species_id(self, species_id: Optional[int], species_name: Optional[str]) -> Optional[int]:
        if species_id is not None:
            return species_id
        if not species_name:
            return None
        species = await self.species_repo.get_by_name(species_name)
        return species.id if species else None

    async def handle_upload(
        self,
        *,
        user_id: UUID,
        filename: str,
        file_bytes: bytes,
        content_type: str,
        consent: str,
        notes: Optional[str],
        species_id: Optional[int],
        species_name: Optional[str],
    ) -> dict:
        resolved_species_id = await self._resolve_species_id(species_id, species_name)
        if species_name and resolved_species_id is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Unknown species '{species_name}'",
            )

        public_url = await supabase_storage.upload_user_image(file_bytes, filename)
        if not public_url:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to store file",
            )

        image_payload = ImagesInsert(
            id=uuid4(),
            file_path=public_url,
            image_type="uploaded",
            user_id=user_id,
            species_id=resolved_species_id,
            status=PublicImageStatusEnum.PENDING_CLIP,
            file_format=content_type,
        )
        image_record = await self.images_repo.insert(image_payload)
        if not image_record:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to persist uploaded image metadata",
            )

        metadata_payload = UploadedImagesInsert(
            image_id=image_record.id,
            original_filename=filename,
            extra_metadata={"consent": consent, "notes": notes} if notes else {"consent": consent},
        )
        await self.uploaded_repo.insert(metadata_payload)
        logger.info("Stored user upload %s", image_record.id)

        return {"image_id": str(image_record.id), "public_url": public_url}


upload_service = UploadService()
