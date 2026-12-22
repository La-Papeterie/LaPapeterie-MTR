package fr.lapapeterie.mtr.client.seat;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.network.chat.Component;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.mtr.core.data.VehicleRidingEntity;
import org.mtr.mapping.holder.Vector3d;
import org.mtr.mod.client.MinecraftClientData;
import org.mtr.mod.client.VehicleRidingMovement;
import org.mtr.mod.data.VehicleExtension;
import org.mtr.mod.render.PositionAndRotation;

import javax.annotation.Nullable;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/**
 * Sieges des vehicules MTR. Leurs positions viennent de vehicle_seats.json (genere par tools/gen_seats.py a partir
 * des modeles). Aucun paquet reseau : MTR transmet deja la position de chaque passager dans la voiture, et un
 * passager place exactement sur un siege est donc assis pour tous les clients.
 */
public final class VehicleSeats {
    /** Hauteur du dessous des cuisses, en pose assise, au-dessus des pieds de l'entite. */
    private static final double HIP = 0.586;
    private static final double REACH = 3;
    private static final double VIEW_LIMIT = 105; // comme dans un bateau
    private static final long STALE_MILLIS = 500;

    /** Position dans le repere de la voiture ; y = pieds du joueur ; (dirX, dirZ) = sens du regard. */
    public record Seat(double x, double y, double z, int dirX, int dirZ) {
        boolean holds(VehicleRidingEntity rider) {
            return Math.abs(rider.getX() - x) < 0.01 && Math.abs(rider.getY() - y) < 0.01 && Math.abs(rider.getZ() - z) < 0.01;
        }
    }

    private record Car(long vehicleId, int number, PositionAndRotation position, Vector3d rider, long time) {
    }

    private record Pose(float yaw, long time) {
    }

    private static final Map<String, List<Seat>> SEATS = load();
    private static final Map<UUID, Pose> POSES = new HashMap<>();
    @Nullable private static Car car;
    @Nullable private static Seat seat;
    private static long seatVehicle;
    private static int seatCar;
    private static Vector3d standing;

    private VehicleSeats() {
    }

    private static Map<String, List<Seat>> load() {
        try (InputStream in = VehicleSeats.class.getResourceAsStream("/assets/lapapeterie_mtr/vehicle_seats.json")) {
            JsonObject json = JsonParser.parseReader(new InputStreamReader(in, StandardCharsets.UTF_8)).getAsJsonObject();
            List<List<Seat>> layouts = new ArrayList<>();
            for (JsonElement layout : json.getAsJsonArray("layouts")) {
                List<Seat> seats = new ArrayList<>();
                for (JsonElement element : layout.getAsJsonArray()) {
                    JsonArray s = element.getAsJsonArray();
                    int facing = s.get(3).getAsInt(); // 0 : +z, 1 : -z, 2 : +x, 3 : -x
                    seats.add(new Seat(s.get(0).getAsDouble(), s.get(1).getAsDouble() - HIP, s.get(2).getAsDouble(),
                            facing == 2 ? 1 : facing == 3 ? -1 : 0, facing == 0 ? 1 : facing == 1 ? -1 : 0));
                }
                layouts.add(seats);
            }
            Map<String, List<Seat>> result = new HashMap<>();
            json.getAsJsonObject("vehicles").entrySet().forEach(e -> result.put(e.getKey(), layouts.get(e.getValue().getAsInt())));
            return result;
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    @Nullable
    private static VehicleExtension vehicle(long id) {
        for (VehicleExtension vehicle : MinecraftClientData.getInstance().vehicles) {
            if (vehicle.getId() == id) return vehicle;
        }
        return null;
    }

    private static List<Seat> seats(VehicleExtension vehicle, int carNumber) {
        return SEATS.getOrDefault(vehicle.vehicleExtraData.immutableVehicleCars.get(carNumber).getVehicleId(), List.of());
    }

    private static float worldYaw(Seat seat, PositionAndRotation position) {
        Vector3d dir = new Vector3d(seat.dirX, 0, seat.dirZ).rotateX((float) position.pitch).rotateY((float) position.yaw);
        return (float) Math.toDegrees(Math.atan2(-dir.getXMapped(), dir.getZMapped()));
    }

    /** Appele pour chaque voiture affichee : retient quels autres joueurs sont assis. */
    public static void onCar(long vehicleId, int carNumber, PositionAndRotation position) {
        VehicleExtension vehicle = vehicle(vehicleId);
        LocalPlayer player = Minecraft.getInstance().player;
        if (vehicle == null || player == null) return;
        List<Seat> seats = seats(vehicle, carNumber);
        if (seats.isEmpty()) return;
        vehicle.vehicleExtraData.iterateRidingEntities(rider -> {
            if (rider.getRidingCar() != carNumber || rider.getIsOnGangway() || rider.uuid.equals(player.getUUID())) return;
            for (Seat s : seats) {
                if (s.holds(rider)) {
                    POSES.put(rider.uuid, new Pose(worldYaw(s, position), System.currentTimeMillis()));
                    return;
                }
            }
            POSES.remove(rider.uuid);
        });
    }

    /** Appele pour la voiture ou se trouve le joueur local ; renvoie son siege s'il est assis. */
    @Nullable
    public static Seat onRidingCar(long vehicleId, int carNumber, PositionAndRotation position, Vector3d rider) {
        car = new Car(vehicleId, carNumber, position, rider, System.currentTimeMillis());
        return seat != null && seatVehicle == vehicleId && seatCar == carNumber ? seat : null;
    }

    /** Pose du joueur local, et limite de rotation de la tete. */
    public static void hold(Seat seat, PositionAndRotation position) {
        LocalPlayer player = Minecraft.getInstance().player;
        float yaw = worldYaw(seat, position);
        POSES.put(player.getUUID(), new Pose(yaw, System.currentTimeMillis()));
        float turn = Mth.wrapDegrees(player.getYRot() - yaw);
        float excess = (float) Mth.clamp(turn, -VIEW_LIMIT, VIEW_LIMIT) - turn;
        player.yRotO += excess;
        player.setYRot(player.getYRot() + excess);
        player.setYHeadRot(player.getYRot());
    }

    /** Clic droit : s'assoit sur le siege vise. Renvoie vrai si le clic a servi. */
    public static boolean trySit() {
        Minecraft minecraft = Minecraft.getInstance();
        LocalPlayer player = minecraft.player;
        if (car == null || player == null || player.isSpectator() || player.isShiftKeyDown()
                || !VehicleRidingMovement.isRiding(car.vehicleId) || System.currentTimeMillis() - car.time > STALE_MILLIS) return false;
        VehicleExtension vehicle = vehicle(car.vehicleId);
        if (vehicle == null) return false;
        Vec3 eye = player.getEyePosition();
        Vec3 from = toCar(eye);
        Vec3 to = toCar(eye.add(player.getLookAngle().scale(REACH)));
        Seat target = null;
        double best = Double.MAX_VALUE;
        for (Seat s : seats(vehicle, car.number)) {
            double top = s.y + HIP;
            AABB box = new AABB(s.x - 0.25, top - 0.2, s.z - 0.25, s.x + 0.25, top + 0.6, s.z + 0.25);
            if (!box.contains(from) && box.clip(from, to).isEmpty()) continue;
            // Le siege le plus au centre du regard, pas le premier touche : sinon la place couloir masque la place fenetre.
            Vec3 offset = new Vec3(s.x, top, s.z).subtract(from);
            double distance = offset.cross(to.subtract(from).normalize()).lengthSqr();
            if (s != seat && distance < best) {
                best = distance;
                target = s;
            }
        }
        if (target == null) return false;
        Seat chosen = target;
        boolean[] taken = {false};
        vehicle.vehicleExtraData.iterateRidingEntities(rider -> taken[0] |= rider.getRidingCar() == car.number
                && !rider.uuid.equals(player.getUUID()) && chosen.holds(rider));
        if (taken[0]) return false;
        if (seat == null) standing = car.rider;
        seat = chosen;
        seatVehicle = car.vehicleId;
        seatCar = car.number;
        float yaw = worldYaw(chosen, car.position);
        player.setYRot(yaw);
        player.yRotO = yaw;
        player.setXRot(0);
        minecraft.gui.setOverlayMessage(Component.translatable("mount.onboard", minecraft.options.keyShift.getTranslatedKeyMessage()), false);
        return true;
    }

    private static Vec3 toCar(Vec3 world) {
        Vector3d v = car.position.transformBackwards(new Vector3d(world.x, world.y, world.z), Vector3d::rotateX, Vector3d::rotateY, Vector3d::add);
        return new Vec3(v.getXMapped(), v.getYMapped(), v.getZMapped());
    }

    /** Renvoie l'endroit ou remettre le joueur debout s'il vient de se lever, sinon null. */
    @Nullable
    public static Vector3d tick() {
        if (seat == null) return null;
        LocalPlayer player = Minecraft.getInstance().player;
        boolean riding = VehicleRidingMovement.isRiding(seatVehicle);
        if (riding && player != null && !player.isShiftKeyDown() && !player.isSpectator()) return null;
        seat = null;
        if (player != null) POSES.remove(player.getUUID());
        return riding ? standing : null;
    }

    /** Orientation du siege occupe par ce joueur, ou null s'il n'est pas assis dans un vehicule. */
    @Nullable
    public static Float yawOf(UUID player) {
        Pose pose = POSES.get(player);
        return pose == null || System.currentTimeMillis() - pose.time > STALE_MILLIS ? null : (Float) pose.yaw;
    }
}
