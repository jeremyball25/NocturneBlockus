package com.brand.blockus.registry.content;

import com.brand.blockus.Blockus;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.block.Block;

import java.util.function.BiFunction;
import java.util.function.Function;

public class BlockusItems {

    public static Item register(ResourceKey<Item> key, Function<Item.Properties, Item> itemFactory, Item.Properties properties) {
        return Registry.register(BuiltInRegistries.ITEM, key, itemFactory.apply(properties));
    }

    public static Item register(Block block, BiFunction<Block, Item.Properties, Item> itemFactory, final Item.Properties properties) {
        return register(blockIdToItemId(block.builtInRegistryHolder().key()), (p) -> itemFactory.apply(block, p), properties);
    }

    public static ResourceKey<Item> blockIdToItemId(ResourceKey<Block> blockName) {
        return ResourceKey.create(Registries.ITEM, blockName.location());
    }

    public static Item register(String name, Function<Item.Properties, Item> itemFactory, Item.Properties properties) {
        return register(ResourceKey.create(Registries.ITEM, Blockus.id(name)), itemFactory, properties);
    }

    public static Item register(String name) {
        return register(name, Item::new, new Item.Properties());
    }
}
