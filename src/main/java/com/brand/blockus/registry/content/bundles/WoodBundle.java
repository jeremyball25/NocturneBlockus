package com.brand.blockus.registry.content.bundles;

import com.brand.blockus.registry.content.BlockusItems;
import com.brand.blockus.utils.helper.BlockFactory;
import net.minecraft.world.item.HangingSignItem;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.SignItem;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.minecraft.world.level.block.state.properties.BlockSetType;
import net.minecraft.world.level.block.state.properties.NoteBlockInstrument;
import net.minecraft.world.level.block.state.properties.WoodType;
import net.minecraft.world.level.material.MapColor;

import java.util.ArrayList;
import java.util.List;

public record WoodBundle(
    String type,
    boolean burnable,
    Block base,
    Block planks,
    Block stairs,
    Block slab,
    Block fence,
    Block fenceGate,
    Block door,
    Block trapdoor,
    Block pressurePlate,
    Block button,
    Block standingSign,
    Block wallSign,
    Item sign,
    Block ceilingHangingSign,
    Block wallHangingSign,
    Item hangingSign
) {

    public static final List<WoodBundle> LIST = new ArrayList<>();

    public static List<WoodBundle> values() {
        return LIST;
    }

    public static Builder of(String type, Block base, MapColor color, SoundType sound, WoodType woodType, BlockSetType blockSetType, boolean burnable) {
        return new Builder(type, base, color, sound, woodType, blockSetType, burnable);
    }

    public static BlockBehaviour.Properties copyLootTable(Block block, MapColor color, boolean burnable) {
        BlockBehaviour.Properties properties = BlockFactory.create().mapColor(color).instrument(NoteBlockInstrument.BASS).noCollission().strength(1.0F);
        if (burnable) {
            properties = properties.ignitedByLava();
        }
        return properties;
    }

    public static class Builder {
        public final String type;
        public final Block base;
        public final MapColor color;
        public final SoundType sound;
        public final WoodType woodType;
        public final BlockSetType blockSetType;
        public final boolean burnable;

        public Builder(String type, Block base, MapColor color, SoundType sound, WoodType woodType, BlockSetType blockSetType, boolean burnable) {
            this.type = type;
            this.base = base;
            this.color = color;
            this.sound = sound;
            this.woodType = woodType;
            this.blockSetType = blockSetType;
            this.burnable = burnable;
        }

        public WoodBundle register() {
            BlockBehaviour.Properties blockProperties = BlockFactory.create().mapColor(color).instrument(NoteBlockInstrument.BASS).strength(2.0F, 3.0F).sound(sound);
            BlockBehaviour.Properties doorTrapdoorProperties = BlockFactory.doorTrapdoorBlockProperties(0.1f, 0.8f, sound, color, NoteBlockInstrument.BASS);
            BlockBehaviour.Properties signProperties = BlockFactory.create().mapColor(color).noCollission().strength(1.0F);

            if (burnable) {
                blockProperties = blockProperties.ignitedByLava();
                doorTrapdoorProperties = doorTrapdoorProperties.ignitedByLava();
                signProperties = signProperties.ignitedByLava();
            }

            Block planks = BlockFactory.registerOf(type + "_planks", blockProperties);
            Block stairs = BlockFactory.stairs(planks);
            Block slab = BlockFactory.slab(planks);
            Block fence = BlockFactory.registerCopy(type + "_fence", FenceBlock::new, base);
            Block fenceGate = BlockFactory.registerCopy(type + "_fence_gate", (properties) -> new FenceGateBlock(properties, woodType), base);
            Block door = BlockFactory.registerOf(type + "_door", (properties) -> new DoorBlock(properties, blockSetType), doorTrapdoorProperties);
            Block trapdoor = BlockFactory.registerOf(type + "_trapdoor", (properties) -> new TrapDoorBlock(properties, blockSetType), doorTrapdoorProperties);
            Block pressurePlate = BlockFactory.pressurePlate(planks, blockSetType);
            Block button = BlockFactory.button(planks, blockSetType, 30);

            Block standingSign = BlockFactory.registerNoItem(type + "_sign", (properties) -> new StandingSignBlock(properties, woodType), signProperties);
            Block wallSign = BlockFactory.registerNoItem(type + "_wall_sign", (properties) -> new WallSignBlock(properties, woodType), WoodBundle.copyLootTable(standingSign, color, burnable));
            Item sign = BlockusItems.register(standingSign, (block, properties) -> new SignItem(properties, block, wallSign), new Item.Properties().stacksTo(16));

            Block ceilingHangingSign = BlockFactory.registerNoItem(type + "_hanging_sign", (properties) -> new CeilingHangingSignBlock(properties, woodType), signProperties);
            Block wallHangingSign = BlockFactory.registerNoItem(type + "_wall_hanging_sign", (properties) -> new WallHangingSignBlock(properties, woodType), WoodBundle.copyLootTable(ceilingHangingSign, color, burnable));
            Item hangingSign = BlockusItems.register(ceilingHangingSign, (block, properties) -> new HangingSignItem(block, wallHangingSign, properties), new Item.Properties().stacksTo(16));

            WoodBundle bundle = new WoodBundle(type, burnable, base, planks, stairs, slab, fence, fenceGate, door, trapdoor, pressurePlate, button, standingSign, wallSign, sign, ceilingHangingSign, wallHangingSign, hangingSign);

            LIST.add(bundle);
            return bundle;
        }
    }
}


