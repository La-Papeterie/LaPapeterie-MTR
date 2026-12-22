package fr.lapapeterie.mtr.mixin;

import fr.lapapeterie.mtr.client.seat.VehicleSeats;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import org.mtr.libraries.it.unimi.dsi.fastutil.objects.ObjectArrayList;
import org.mtr.libraries.it.unimi.dsi.fastutil.objects.ObjectBooleanImmutablePair;
import org.mtr.mapping.holder.Box;
import org.mtr.mapping.holder.Vector3d;
import org.mtr.mod.client.GangwayMovementPositions;
import org.mtr.mod.client.VehicleRidingMovement;
import org.mtr.mod.render.PositionAndRotation;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Keep crouch available for walking inside a vehicle without treating it as the exit command, and hold seated players in place. */
@Mixin(value = VehicleRidingMovement.class, remap = false)
public abstract class VehicleRidingMovementMixin {
    @Shadow private static float shiftHoldingTicks;
    @Shadow private static int ridingVehicleCarNumber;
    @Shadow private static double ridingVehicleX;
    @Shadow private static double ridingVehicleY;
    @Shadow private static double ridingVehicleZ;
    @Shadow private static boolean isOnGangway;
    @Shadow private static int ridingVehicleCooldown;
    @Shadow private static Vector3d ridingPositionCache;
    @Shadow private static Double ridingYawDifference;
    @Shadow private static double previousVehicleYaw;
    @Unique private static VehicleSeats.Seat lapapeterie$sentSeat;

    @Shadow
    private static void movePlayer(double x, double y, double z) {
        throw new AssertionError();
    }

    @Shadow
    private static void sendUpdate(boolean dismount) {
        throw new AssertionError();
    }

    @Inject(method = "tick()V", at = @At("TAIL"))
    private static void lapapeterie$disableDismountHold(CallbackInfo ci) {
        // MTR reads this counter to trigger its 30-tick dismount; zero it after its tick logic.
        shiftHoldingTicks = 0;
        Vector3d standing = VehicleSeats.tick();
        if (standing != null) {
            ridingVehicleX = standing.getXMapped();
            ridingVehicleY = standing.getYMapped();
            ridingVehicleZ = standing.getZMapped();
            sendUpdate(false);
        }
    }

    @Inject(method = "startRiding", at = @At("HEAD"))
    private static void lapapeterie$allowBoardingWhileSneaking(CallbackInfo ci) {
        shiftHoldingTicks = 0;
    }

    @Inject(method = "movePlayer(JJILorg/mtr/libraries/it/unimi/dsi/fastutil/objects/ObjectArrayList;Lorg/mtr/mod/client/GangwayMovementPositions;Lorg/mtr/mod/client/GangwayMovementPositions;Lorg/mtr/mod/client/GangwayMovementPositions;Lorg/mtr/mod/render/PositionAndRotation;)V",
            at = @At("HEAD"), cancellable = true)
    private static void lapapeterie$holdSeated(long millisElapsed, long vehicleId, int carNumber, ObjectArrayList<ObjectBooleanImmutablePair<Box>> floorsAndDoorways,
                                               GangwayMovementPositions previous, GangwayMovementPositions current1, GangwayMovementPositions current2,
                                               PositionAndRotation position, CallbackInfo ci) {
        VehicleSeats.onCar(vehicleId, carNumber, position);
        LocalPlayer player = Minecraft.getInstance().player;
        if (player == null || !VehicleRidingMovement.isRiding(vehicleId) || ridingVehicleCarNumber != carNumber || isOnGangway) return;
        VehicleSeats.Seat seat = VehicleSeats.onRidingCar(vehicleId, carNumber, position, new Vector3d(ridingVehicleX, ridingVehicleY, ridingVehicleZ));
        if (seat != null) {
            // Meme suivi que MTR pour un passager immobile, mais a la hauteur du siege au lieu du sol.
            ridingVehicleCooldown = 0;
            ridingVehicleX = seat.x();
            ridingVehicleY = seat.y();
            ridingVehicleZ = seat.z();
            ridingPositionCache = new Vector3d(ridingVehicleX, ridingVehicleY, ridingVehicleZ);
            Vector3d world = position.transformForwards(ridingPositionCache, Vector3d::rotateX, Vector3d::rotateY, Vector3d::add);
            movePlayer(world.getXMapped(), world.getYMapped(), world.getZMapped());
            float oldYaw = player.getYRot();
            player.setYRot((float) (Math.toDegrees(previousVehicleYaw - position.yaw) + oldYaw));
            ridingYawDifference = Math.abs(position.yaw - previousVehicleYaw) > 0.001 ? previousVehicleYaw + Math.toRadians(oldYaw) : null;
            previousVehicleYaw = position.yaw;
            VehicleSeats.hold(seat, position);
            if (seat != lapapeterie$sentSeat) sendUpdate(false);
            ci.cancel();
        }
        lapapeterie$sentSeat = seat;
    }
}
