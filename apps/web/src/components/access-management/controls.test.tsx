import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it, vi } from "vitest";
import type { Invitation } from "../../lib/access-management/data";

vi.mock("next/navigation", () => ({ useRouter: () => ({ push: vi.fn(), refresh: vi.fn() }) }));
vi.mock("../../lib/access-management/actions", () => ({
  createInvitation: vi.fn(), resendInvitation: vi.fn(), renewExpiredInvitation: vi.fn(),
  revokeInvitation: vi.fn(), changeInstitutionalRole: vi.fn(), getRoleDetails: vi.fn(),
}));

import { InvitationControls } from "./controls";

const invitation: Invitation = {
  id: "11111111-1111-4111-8111-111111111111", memberId: "22222222-2222-4222-8222-222222222222",
  name: "Pessoa Convidada", email: "pessoa@unijorge.pro.br", initialRole: "COORDENADOR",
  createdAt: "2026-11-25T12:00:00Z", expiresAt: "2026-11-28T12:00:00Z",
  acceptedAt: null, revokedAt: null, sendState: "DELIVERED", sendAttempts: 1,
  sendErrorCode: null, lastSendAt: "2026-11-25T12:00:00Z",
};

describe("ações de convite", () => {
  it("oferece reenvio por três dias apenas ao convite expirado", () => {
    const expired = renderToStaticMarkup(<InvitationControls invitation={invitation} expired />);
    expect(expired).toContain("Reenviar por 3 dias");
    expect(renderToStaticMarkup(<InvitationControls invitation={invitation} />)).not.toContain("Reenviar por 3 dias");
    expect(renderToStaticMarkup(<InvitationControls invitation={{ ...invitation, revokedAt: "2026-11-29T12:00:00Z" }} expired />)).not.toContain("Reenviar por 3 dias");
    expect(renderToStaticMarkup(<InvitationControls invitation={{ ...invitation, acceptedAt: "2026-11-27T12:00:00Z" }} expired />)).not.toContain("Reenviar por 3 dias");
  });
});
