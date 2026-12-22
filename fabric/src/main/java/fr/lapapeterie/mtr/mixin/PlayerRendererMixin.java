package fr.lapapeterie.mtr.mixin;

import com.mojang.blaze3d.vertex.PoseStack;
import fr.lapapeterie.mtr.client.seat.VehicleSeats;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Tourne le corps d'un joueur assis dans le sens de son siege. */
@Mixin(PlayerRenderer.class)
public abstract class PlayerRendererMixin {
    @Inject(method = "render(Lnet/minecraft/client/player/AbstractClientPlayer;FFLcom/mojang/blaze3d/vertex/PoseStack;Lnet/minecraft/client/renderer/MultiBufferSource;I)V", at = @At("HEAD"))
    private void lapapeterie$faceSeat(AbstractClientPlayer player, float yaw, float partialTick, PoseStack pose, MultiBufferSource buffer, int light, CallbackInfo ci) {
        Float seatYaw = VehicleSeats.yawOf(player.getUUID());
        if (seatYaw != null) player.yBodyRot = player.yBodyRotO = seatYaw;
    }
}
