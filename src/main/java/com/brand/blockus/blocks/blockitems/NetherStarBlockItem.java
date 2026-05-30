package com.brand.blockus.blocks.blockitems;

import com.brand.blockus.Blockus;
import net.minecraft.ChatFormatting;
import net.minecraft.Util;
import net.minecraft.network.chat.CommonComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import org.jetbrains.annotations.Nullable;

import java.util.List;

public class NetherStarBlockItem extends BlockItem {

    public NetherStarBlockItem(Block block, Properties properties) {
        super(block, properties);
    }

    public boolean isFoil(ItemStack stack) {
        return true;
    }

    @Override
    public void appendHoverText(ItemStack stack, @Nullable Level world, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(CommonComponents.EMPTY);
        tooltip.add(Component.translatable(Util.makeDescriptionId("blockitem", Blockus.id("when_stepped_on"))).withStyle(ChatFormatting.GRAY));
        tooltip.add(CommonComponents.space().append(MobEffects.REGENERATION.getDisplayName()).append(" IV").withStyle(ChatFormatting.BLUE));
        tooltip.add(CommonComponents.space().append(MobEffects.ABSORPTION.getDisplayName()).append(" IV").withStyle(ChatFormatting.BLUE).append(" - 00:45"));
        tooltip.add(CommonComponents.space().append(MobEffects.DAMAGE_BOOST.getDisplayName()).append(" III").withStyle(ChatFormatting.BLUE).append(" - 00:04"));
    }
}
