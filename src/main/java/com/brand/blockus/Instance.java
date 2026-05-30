package com.brand.blockus;

import net.fabricmc.fabric.api.registry.FlammableBlockRegistry;
import net.fabricmc.fabric.api.registry.FuelRegistry;

import static com.brand.blockus.registry.content.BlockusBlocks.*;

public class Instance {
    public static void init() {
        // Fuel
        FuelRegistry.INSTANCE.add(PAPER_DOOR, 100);
        FuelRegistry.INSTANCE.add(PAPER_TRAPDOOR, 150);
        FuelRegistry.INSTANCE.add(FRAMED_PAPER_BLOCK, 300);
        FuelRegistry.INSTANCE.add(PAPER_WALL, 150);
        FuelRegistry.INSTANCE.add(PAPER_LAMP, 300);
        FuelRegistry.INSTANCE.add(PAPER_BLOCK, 400);

        // Flammable
        FlammableBlockRegistry.getDefaultInstance().add(FRAMED_PAPER_BLOCK, 30, 60);
        FlammableBlockRegistry.getDefaultInstance().add(PAPER_WALL, 30, 60);
        FlammableBlockRegistry.getDefaultInstance().add(PAPER_BLOCK, 30, 60);
        FlammableBlockRegistry.getDefaultInstance().add(BURNT_PAPER_BLOCK, 5, 60);
    }
}

