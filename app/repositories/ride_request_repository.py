"""Repositório de RideRequest.

Responsabilidade única: interagir com o banco para persistir e consultar
solicitações de corrida.

Este core armazena apenas o suficiente para apoiar o fluxo de "ajuda"
quando o sistema de solicitações está lotado.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.ride_request import RideRequest


class RideRequestRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def criar_solicitacao(
        self,
        *,
        origin_service_id: str,
        passenger_id: str,
        origin_lat: float,
        origin_lng: float,
        destination_lat: float,
        destination_lng: float,
        origin_address: Optional[str],
        destination_address: Optional[str],
        logical_timestamp: int,
    ) -> RideRequest:
        req = RideRequest(
            origin_service_id=origin_service_id,
            passenger_id=passenger_id,
            origin_lat=origin_lat,
            origin_lng=origin_lng,
            origin_address=origin_address,
            destination_lat=destination_lat,
            destination_lng=destination_lng,
            destination_address=destination_address,
            logical_timestamp=logical_timestamp,
            status="pending",
        )

        self.db.add(req)
        await self.db.commit()
        await self.db.refresh(req)
        return req

    async def buscar_por_uuid(self, uuid: str) -> Optional[RideRequest]:
        result = await self.db.execute(select(RideRequest).where(RideRequest.uuid == uuid))
        return result.scalar_one_or_none()

    async def listar_pending(self, limit: int = 50) -> list[RideRequest]:
        result = await self.db.execute(
            select(RideRequest)
            .where(RideRequest.status == "pending")
            .order_by(RideRequest.requested_at)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def atribuir_para_grupo(self, *, uuid: str, group_id: str) -> Optional[RideRequest]:
        """Marca a solicitação como atribuída para um grupo.

        Retorna a solicitação atualizada ou None se não existir.
        """
        req = await self.buscar_por_uuid(uuid)
        if req is None:
            return None

        req.assigned_group_id = group_id
        req.status = "assigned"
        req.updated_at = datetime.utcnow()

        await self.db.commit()
        await self.db.refresh(req)
        return req

    async def cancelar(self, *, uuid: str) -> Optional[RideRequest]:
        req = await self.buscar_por_uuid(uuid)
        if req is None:
            return None

        req.status = "cancelled"
        req.updated_at = datetime.utcnow()

        await self.db.commit()
        await self.db.refresh(req)
        return req

