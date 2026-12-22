package fr.lapapeterie.mtr.mixin;

import fr.lapapeterie.mtr.client.seat.VehicleSeats;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/** Pose assise (jambes pliees, bras immobiles) dans les vehicules MTR. */
@Mixin(HumanoidModel.class)
public abstract class HumanoidModelMixin {
    @ModifyVariable(method = "setupAnim(Lnet/minecraft/world/entity/LivingEntity;FFFFF)V", at = @At("HEAD"), argsOnly = true, ordinal = 1)
    private float lapapeterie$sit(float limbSwingAmount, LivingEntity entity) {
        if (!(entity instanceof Player) || VehicleSeats.yawOf(entity.getUUID()) == null) return limbSwingAmount;
        ((EntityModel<?>) (Object) this).riding = true;
        return 0;
    }
}
