package fr.lapapeterie.mtr.mixin;

import fr.lapapeterie.mtr.client.seat.VehicleSeats;
import net.minecraft.client.Minecraft;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Clic droit sur un siege de vehicule MTR. */
@Mixin(Minecraft.class)
public abstract class MinecraftMixin {
    @Inject(method = "startUseItem", at = @At("HEAD"), cancellable = true)
    private void lapapeterie$sit(CallbackInfo ci) {
        if (VehicleSeats.trySit()) ci.cancel();
    }
}
